"""Verify that local source files match the original study inputs."""
import hashlib
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = Path(os.environ.get('NBA_DATA_DIR', ROOT / 'data' / 'raw')).expanduser()
EXPECTED = {
    'PlayerStatisticsExtended.csv': 'd52631597021048eb29c5905afcb54cc35d0643189da2aa5893c9eb2fb7f61d5',
    'Players.csv': 'e7d530faa10368a0c8fad6ab111a86f0adc6bfdecbda27945f802afe11bf3858',
}

def main():
    failed = False
    for filename, expected in EXPECTED.items():
        path = DATA_DIR / filename
        if not path.is_file():
            print(f'MISSING  {filename}  Download it following DATA_SOURCES.md.')
            failed = True
            continue
        digest = hashlib.sha256()
        with path.open('rb') as source:
            for block in iter(lambda: source.read(1024 * 1024), b''):
                digest.update(block)
        matches = digest.hexdigest() == expected
        status = 'MATCH' if matches else 'DIFFERENT VERSION'
        print(f'{status}  {filename}  {digest.hexdigest()}')
        failed = failed or not matches
    return 1 if failed else 0

if __name__ == '__main__':
    raise SystemExit(main())
