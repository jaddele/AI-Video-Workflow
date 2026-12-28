"""Read-only verification of a JSON Timeline Lock and its v2 candidate."""
import argparse
from datetime import datetime
from fractions import Fraction
import hashlib
import io
import json
from math import ceil
from pathlib import Path
import re
import sys
import wave

from artifacts import ApprovedInputSnapshot, CandidateSnapshot, bytes_digest, strict_json_equal
from timeline_engine import clip_bounds, integer, select_cues, parse_source_cues, render_derived


APPROVAL_KEYS = {
    'schema_version', 'lock_id', 'source_audio_sha256', 'source_srt_sha256',
    'sample_rate', 'sample_count', 'channels', 'duration', 'fps', 'approver',
    'approved_at', 'approval_evidence',
}


def ratio(value, name):
    if not isinstance(value, dict) or set(value) != {'numerator', 'denominator'}:
        raise ValueError(f'{name} needs integer numerator and denominator')
    return Fraction(integer(value['numerator'], f'{name}.numerator', 1),
                    integer(value['denominator'], f'{name}.denominator', 1))


def parse_fps(text):
    if not re.fullmatch(r'[0-9]+(?:/[0-9]+)?', text):
        raise ValueError('fps must be a positive integer or ratio, e.g. 30 or 30000/1001')
    numerator, _, denominator = text.partition('/')
    if denominator and int(denominator) == 0:
        raise ValueError('fps denominator must be greater than zero')
    fps = Fraction(int(numerator), int(denominator) if denominator else 1)
    if fps <= 0:
        raise ValueError('fps must be positive')
    return fps


def read_candidate(candidate):
    snapshot = CandidateSnapshot(candidate)
    timeline = json.loads(snapshot.files['timeline.json'])
    if not isinstance(timeline, dict) or type(timeline.get('schemaVersion')) is not int or timeline['schemaVersion'] != 2:
        raise ValueError('Expected a version 2 candidate with manifest and timeline.json')
    return timeline, snapshot, snapshot.manifest_hash


def wav_shape(path):
    stream = io.BytesIO(path) if isinstance(path, bytes) else str(path)
    with wave.open(stream, 'rb') as wav:
        rate, channels, count = wav.getframerate(), wav.getnchannels(), wav.getnframes()
        width = wav.getsampwidth()
        if wav.getcomptype() != 'NONE' or width not in (1, 2, 3, 4):
            raise ValueError('WAV must use uncompressed integer PCM at 8, 16, 24 or 32 bits')
        bytes_per_frame = channels * width
        remaining = count
        while remaining:
            chunk = min(remaining, 65536)
            if len(wav.readframes(chunk)) != chunk * bytes_per_frame:
                raise ValueError('WAV contains fewer PCM frames than declared')
            remaining -= chunk
    return rate, channels, count, width * 8


def pcm16(data, width):
    if width == 2:
        return data
    result = bytearray(2 * (len(data) // width))
    if width == 1:
        result[1::2] = bytes(value ^ 0x80 for value in data)
    else:
        result[::2] = data[width-2::width]
        result[1::2] = data[width-1::width]
    return bytes(result)


def verify_pcm_slice(source, candidate_audio, start, count):
    # The candidate generator emits signed 16-bit PCM with no resampling or dithering.
    with wave.open(io.BytesIO(source), 'rb') as approved, wave.open(io.BytesIO(candidate_audio), 'rb') as actual:
        approved.setpos(start)
        width = approved.getsampwidth()
        for offset in range(0, count, 65536):
            frames = min(65536, count - offset)
            if actual.readframes(frames) != pcm16(approved.readframes(frames), width):
                raise ValueError('Candidate WAV PCM samples differ from the approved source interval')


def verify_lock(approval_path, audio, srt, candidate, *, expected_fps=None, candidate_state=None):
    """Verify the record's consistency, not the identity or authority of its author."""
    inputs = ApprovedInputSnapshot(approval_path, audio, srt)
    raw = inputs.contents['approval']
    approval_hash = inputs.hashes['approval']
    audio_bytes = inputs.contents['audio']
    srt_bytes = inputs.contents['srt']
    lock = json.loads(raw)
    if (not isinstance(lock, dict) or not APPROVAL_KEYS <= lock.keys()
            or lock.keys() - APPROVAL_KEYS - {'pcm_bit_depth'}
            or type(lock['schema_version']) is not int or lock['schema_version'] != 1):
        raise ValueError('Invalid version 1 approval record fields')
    for key in ('lock_id', 'approver', 'approved_at', 'approval_evidence'):
        if not isinstance(lock[key], str) or not lock[key].strip() or '\r' in lock[key] or '\n' in lock[key]:
            raise ValueError(f'Approval {key} must be a nonempty single-line string')
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]+)?(?:Z|[+-][0-9]{2}:[0-9]{2})',
                        lock['approved_at']):
        raise ValueError('Approval approved_at must be an ISO 8601 date and time with time zone')
    try:
        datetime.fromisoformat(lock['approved_at'].replace('Z', '+00:00'))
    except ValueError as exc:
        raise ValueError('Approval approved_at must be a valid ISO 8601 date and time with time zone') from exc
    fps = ratio(lock['fps'], 'fps')
    if expected_fps is not None and fps != expected_fps:
        raise ValueError('Storyboard FPS does not match approved FPS')
    hashes = {'audioSha256': lock['source_audio_sha256'], 'srtSha256': lock['source_srt_sha256']}
    for key, value in hashes.items():
        if not isinstance(value, str) or not re.fullmatch(r'[0-9a-f]{64}', value):
            raise ValueError(f'Approval {key} must be a lowercase SHA-256 digest')
    if inputs.hashes['audio'] != hashes['audioSha256'] or inputs.hashes['srt'] != hashes['srtSha256']:
        raise ValueError('Approved source WAV or working SRT SHA-256 mismatch')
    rate, channels, count, depth = wav_shape(audio_bytes)
    if 'pcm_bit_depth' in lock and (type(lock['pcm_bit_depth']) is not int or lock['pcm_bit_depth'] != depth):
        raise ValueError('Source WAV PCM bit depth differs from approval')
    expected_shape = (integer(lock['sample_rate'], 'sample_rate', 1),
                      integer(lock['channels'], 'channels', 1),
                      integer(lock['sample_count'], 'sample_count', 1))
    if (rate, channels, count) != expected_shape:
        raise ValueError('Source WAV sample rate, channel count or sample count differs from approval')
    if ratio(lock['duration'], 'duration') != Fraction(count, rate):
        raise ValueError('Approval duration differs from the exact WAV duration')

    timeline, snapshot, manifest_hash = candidate_state if candidate_state is not None else read_candidate(candidate)
    if timeline['lockId'] != lock['lock_id'] or timeline['sourceHashes'] != hashes:
        raise ValueError('Candidate lockId or input hashes differ from approval')
    clip = timeline['clip']
    start = integer(clip['startSample'], 'clip.startSample')
    end = integer(clip['endSample'], 'clip.endSample', 1)
    span = integer(clip['sampleCount'], 'clip.sampleCount', 1)
    clip_rate = integer(clip['sampleRate'], 'clip.sampleRate', 1)
    duration_ms = integer(timeline['durationMs'], 'durationMs', 1)
    requested = clip['requestedBounds']
    if not isinstance(requested, dict) or set(requested) - {'startSample', 'endSample', 'startMs', 'endMs'}:
        raise ValueError('Invalid candidate requestedBounds')
    requested_start, requested_end, _ = clip_bounds(requested, rate, version=2)
    eof = requested_end is None
    expected_end = count if eof else requested_end
    if (not 0 <= start < end <= count or start != requested_start or end != expected_end
            or clip['endsAtEof'] is not eof or span != end-start or clip_rate != rate
            or duration_ms != ceil(Fraction(span * 1000, rate))):
        raise ValueError('Candidate sample interval, duration or EOF disagrees with approved WAV')
    candidate_audio = snapshot.files['audio.wav']
    if wav_shape(candidate_audio) != (rate, channels, span, 16):
        raise ValueError('Candidate WAV sample rate, channel count, sample count or PCM format disagrees with timeline')
    verify_pcm_slice(audio_bytes, candidate_audio, start, span)
    policy = clip['subtitleBoundary']
    if policy not in ('strict', 'clip'):
        raise ValueError('Invalid candidate subtitle boundary policy')
    expected_cues = select_cues(parse_source_cues(srt_bytes), Fraction(start * 1000, rate),
                                Fraction(end * 1000, rate), version=2, policy=policy)
    if not strict_json_equal(timeline['cues'], expected_cues):
        raise ValueError('Candidate cue mapping differs from the approved working SRT')
    derived = render_derived(timeline, hashes, Fraction(start * 1000, rate),
                             Fraction(end * 1000, rate), start, end, rate, bytes_digest(candidate_audio))
    for name, expected in derived.items():
        if snapshot.files[name] != expected:
            raise ValueError(f'Derived candidate differs from verified timeline: {name}')
    snapshot.assert_current()
    inputs.assert_current()
    return approval_hash


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('approval', 'audio', 'srt', 'candidate'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--fps', help='Optional independent FPS assertion')
    args = parser.parse_args()
    try:
        fps = parse_fps(args.fps) if args.fps is not None else None
        sha = verify_lock(args.approval, args.audio, args.srt, args.candidate, expected_fps=fps)
    except (ValueError, TypeError, KeyError, OSError, wave.Error, EOFError) as exc:
        print(f'Timeline Lock: {exc}', file=sys.stderr)
        return 1
    print(f'Timeline Lock consistency verified: {sha}. Approver authority was not authenticated.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
