"""Deterministic fixture worker. No AI model, API, or private data is used."""
import argparse
import json
from pathlib import Path
import time
import uuid

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--input', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
parser.add_argument('--mode', choices=['normal', 'crash', 'malformed', 'sleep'], default='normal')
args = parser.parse_args()
request = json.loads(args.input.read_text(encoding='utf-8'))
(args.output.parent / 'worker-instance.txt').write_text(str(uuid.uuid4()), encoding='utf-8')
if args.mode == 'crash':
    raise SystemExit(7)
if args.mode == 'sleep':
    time.sleep(5)
if args.mode == 'malformed':
    args.output.write_text('{incomplete', encoding='utf-8')
    raise SystemExit(0)
done = request['previous_summary'] == 'The fixture was inspected.'
result = {'sequence': request['sequence'], 'status': 'complete' if done else 'continue', 'summary': 'The fixture report is ready.' if done else 'The fixture was inspected.', 'next_task': '' if done else 'Write the fixture report.'}
args.output.write_text(json.dumps(result), encoding='utf-8')
