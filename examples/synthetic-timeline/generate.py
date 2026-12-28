"""Create a local synthetic audio/SRT example and run Timeline Engine."""
import argparse
import hashlib
import json
import math
import struct
import subprocess
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parents[1] / 'timeline-engine' / 'timeline_engine.py'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'generated', help='new output directory')
    parser.add_argument('--v2', action='store_true', help='Generate a full-length v2 candidate and shots.json')
    args = parser.parse_args()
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
    digest = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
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
    command = [sys.executable, str(ENGINE), '--config', str(config_path)]
    subprocess.run(command, check=True)
    subprocess.run(command + ['--check'], check=True)
    if args.v2:
        board = out / 'storyboard.md'
        board.write_bytes((HERE / 'storyboard-v2.md').read_bytes())
        command = [sys.executable, str(ENGINE.with_name('storyboard.py')),
                   '--storyboard', str(board), '--candidate', str(out / 'candidate-v01'),
                   '--lock-id', config['lockId'], '--fps', '30']
        shots = out / 'shots.json'
        subprocess.run(command + ['--output', str(shots)], check=True)
        subprocess.run(command + ['--check-output', str(shots)], check=True)
    print(f'Synthetic files: {out}')


if __name__ == '__main__':
    main()
