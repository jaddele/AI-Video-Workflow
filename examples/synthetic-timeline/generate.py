"""Create a local synthetic audio/SRT example and run Timeline Engine."""
import argparse
import hashlib
import json
import math
import struct
import subprocess
import sys
import wave
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parents[1] / 'timeline-engine' / 'timeline_engine.py'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_approval(path, audio, srt, candidate, fps):
    timeline = json.loads((candidate / 'artifacts' / 'timeline.json').read_bytes())
    with wave.open(str(audio), 'rb') as source:
        sample_rate = source.getframerate()
        sample_count = source.getnframes()
        channels = source.getnchannels()
        pcm_bit_depth = source.getsampwidth() * 8
    duration = Fraction(sample_count, sample_rate)
    record = {
        'schema_version': 1,
        'lock_id': timeline['lockId'],
        'source_audio_sha256': digest(audio),
        'source_srt_sha256': digest(srt),
        'sample_rate': sample_rate,
        'sample_count': sample_count,
        'channels': channels,
        'duration': {'numerator': duration.numerator, 'denominator': duration.denominator},
        'fps': {'numerator': fps.numerator, 'denominator': fps.denominator},
        'approver': 'Synthetic example only — not a real approver',
        'approved_at': '2000-01-01T00:00:00Z',
        'approval_evidence': 'Synthetic fixture for mechanical validation only; not evidence of human authorization',
        'pcm_bit_depth': pcm_bit_depth,
    }
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'generated', help='new output directory')
    parser.add_argument('--v2', action='store_true', help='Generate a full-length v2 candidate and shots.json')
    parser.add_argument('--with-approval', action='store_true',
                        help='Run the production checks with a synthetic approval fixture (requires --v2)')
    args = parser.parse_args()
    if args.with_approval and not args.v2:
        parser.error('--with-approval requires --v2')
    out = args.output.resolve()
    # Avoid overwriting an existing directory or any of its contents.
    out.mkdir(parents=True, exist_ok=False)
    audio = out / 'synthetic.wav'
    with wave.open(str(audio), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(48000)
        w.writeframes(b''.join(struct.pack('<h', round(5000 * math.sin(2 * math.pi * 440 * i / 48000))) for i in range(3 * 48000)))
    srt = out / 'synthetic.srt'
    srt.write_text('11\n00:00:00,250 --> 00:00:01,000\nSynthetic example\n\n24\n00:00:01,250 --> 00:00:02,250\nSeek anywhere\n', encoding='utf-8', newline='\n')
    config = {'lockId': 'synthetic-example',
              'source': {'audio': audio.name, 'audioSha256': digest(audio), 'srt': srt.name, 'srtSha256': digest(srt)},
              'clip': {'startMs': 0, 'endMs': 2500, 'sampleRate': 48000},
              'markersMs': [{'name': 'begin', 'timeMs': 0}, {'name': 'middle', 'timeMs': 1250}],
              'output': {'wav': 'clip.wav', 'srt': 'clip.srt', 'javascript': 'captions.js', 'report': 'lock.md'}}
    if args.v2:
        config['schemaVersion'] = 2
        config['clip'] = {'sampleRate': 48000}
        config['output'] = {'candidateDir': 'candidate-v01'}
    config_path = out / 'config.json'
    config_path.write_text(json.dumps(config, indent=2) + '\n', encoding='utf-8', newline='\n')
    command = [sys.executable, '-B', str(ENGINE), '--config', str(config_path)]
    subprocess.run(command, check=True)
    subprocess.run(command + ['--check'], check=True)
    if args.v2:
        candidate = out / config['output']['candidateDir']
        fps = Fraction(30)
        board = out / 'storyboard.md'
        board.write_bytes((HERE / 'storyboard-v2.md').read_bytes())
        command = [sys.executable, '-B', str(ENGINE.with_name('storyboard.py')),
                   '--storyboard', str(board), '--candidate', str(candidate),
                   '--lock-id', config['lockId'], '--fps', str(fps)]
        if args.with_approval:
            approval = out / 'approval.json'
            write_approval(approval, audio, srt, candidate, fps)
            approved_inputs = ['--approval', str(approval), '--audio', str(audio), '--srt', str(srt)]
            subprocess.run([sys.executable, '-B', str(ENGINE.with_name('timeline_lock.py')),
                            '--candidate', str(candidate), '--fps', str(fps), *approved_inputs], check=True)
            command += ['--require-approval', *approved_inputs]
        shots = out / 'shots.json'
        subprocess.run(command + ['--output', str(shots)], check=True)
        subprocess.run(command + ['--check-output', str(shots)], check=True)
        if args.with_approval:
            sys.path.insert(0, str(ENGINE.parent))
            from storyboard import load_production_shots
            loaded = load_production_shots(shots, board, candidate, config['lockId'], fps,
                                           approval=approval, audio=audio, srt=srt)
            # Consume the returned intervals/Cue references, rather than rereading shots.json.
            consumed_frames = 0
            for shot in loaded['shots']:
                consumed_frames += shot['end_frame'] - shot['start_frame']
                print(f"Synthetic consumer {shot['shot_id']}: "
                      f"[{shot['start_frame']}, {shot['end_frame']}) cues={','.join(shot['cue_ids'])}")
            print(f"SYNTHETIC_TESTED: loader consumed {len(loaded['shots'])} shots; "
                  f"{consumed_frames}/{loaded['total_frames']} frames; no rendering")
    print(f'Synthetic files: {out}')


if __name__ == '__main__':
    main()
