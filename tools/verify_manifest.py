"""Verify the SHA-256 of each file listed in the publication manifest."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    manifest = json.loads((ROOT / 'PUBLICATION-MANIFEST.json').read_text(encoding='utf-8'))
    for row in manifest['files']:
        path = (ROOT / row['path']).resolve()
        if ROOT not in path.parents:
            raise SystemExit('FAIL: manifest path escapes the repository')
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
            raise SystemExit('FAIL: changed or missing file: ' + row['path'])
    print(f"PASS: {len(manifest['files'])} listed publication files match")

if __name__ == '__main__':
    main()
