"""CPU-only reference for bounded agent episodes and explicit handoff.

This is a new educational implementation, not the deployed VeniceCLI runner.
It is not a sandbox, an exactly-once executor, or a semantic task grader.
"""
import argparse
import json
import math
import os
from pathlib import Path
import subprocess
import tempfile

MAX_RECORD_BYTES = 65536
MAX_TEXT_CHARS = 16000

def atomic_json(path, value):
    encoded = (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    if len(encoded) > MAX_RECORD_BYTES:
        raise ValueError('Record exceeds the byte limit')
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix='.handoff-', delete=False) as handle:
            temp = Path(handle.name)
            handle.write(encoded)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, path)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()

def read_json(path):
    with path.open('rb') as handle:
        data = handle.read(MAX_RECORD_BYTES + 1)
    if len(data) > MAX_RECORD_BYTES:
        raise ValueError('Record exceeds the byte limit')
    value = json.loads(data)
    if not isinstance(value, dict):
        raise ValueError('Record must be an object')
    return value

def validate_result(result, sequence):
    if set(result) != {'sequence', 'status', 'summary', 'next_task'}:
        raise ValueError('Unexpected result fields')
    if type(result['sequence']) is not int or result['sequence'] < 0 or result['sequence'] != sequence:
        raise ValueError('Result belongs to a different episode')
    if not isinstance(result['status'], str) or result['status'] not in {'continue', 'complete', 'blocked'}:
        raise ValueError('Unknown result status')
    for key in ('summary', 'next_task'):
        if not isinstance(result[key], str) or len(result[key]) > MAX_TEXT_CHARS:
            raise ValueError('Invalid handoff text')
    if not result['summary'].strip():
        raise ValueError('A result summary is required')
    if result['status'] == 'continue' and not result['next_task'].strip():
        raise ValueError('Continuing requires an explicit next task')

def run(root, task, worker, max_episodes=2, timeout=10.0):
    root = Path(root).resolve()
    if type(max_episodes) is not int or max_episodes < 1 or not math.isfinite(timeout) or timeout <= 0:
        raise ValueError('Positive episode and time limits are required')
    if not isinstance(task, str) or not task.strip() or len(task) > MAX_TEXT_CHARS:
        raise ValueError('A bounded nonempty task is required')
    if not worker or not all(isinstance(arg, str) for arg in worker):
        raise ValueError('Worker must be an argument list')
    root.mkdir(parents=True, exist_ok=True)
    lock = root / 'runner.lock'
    try:
        descriptor = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise RuntimeError('Run directory is locked; inspect any prior process before recovery') from None
    os.close(descriptor)
    checkpoint = root / 'checkpoint.json'
    try:
        if checkpoint.exists():
            state = read_json(checkpoint)
            if set(state) != {'sequence', 'status', 'summary', 'next_task'}:
                raise ValueError('Invalid checkpoint fields')
            validate_result(state, state['sequence'])
            if state['status'] in {'complete', 'blocked'}:
                return state
        else:
            state = {'sequence': 0, 'status': 'continue', 'summary': 'No previous episode.', 'next_task': task}
            atomic_json(checkpoint, state)
        for _ in range(max_episodes):
            if (root / 'STOP').exists():
                return state
            sequence = state['sequence'] + 1
            episode = root / ('episode-' + str(sequence).zfill(4))
            # A leftover episode can contain uncertain side effects: never replay it silently.
            try:
                episode.mkdir()
            except FileExistsError:
                raise RuntimeError('Uncommitted episode exists; inspect it before recovery') from None
            input_path, output_path = episode / 'input.json', episode / 'result.json'
            atomic_json(input_path, {'sequence': sequence, 'task': state['next_task'], 'previous_summary': state['summary']})
            reason = None
            try:
                completed = subprocess.run([*worker, '--input', str(input_path), '--output', str(output_path)], shell=False, timeout=timeout, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                if completed.returncode != 0:
                    reason = 'Worker exited unsuccessfully; side effects require inspection.'
                else:
                    result = read_json(output_path)
                    validate_result(result, sequence)
            except subprocess.TimeoutExpired:
                reason = 'Worker timed out; descendant processes and side effects require inspection.'
            except (OSError, ValueError):
                reason = 'Worker result missing or invalid; side effects require inspection.'
            if reason is not None:
                state = dict(state, status='blocked', summary=reason)
                atomic_json(checkpoint, state)
                return state
            state = result
            atomic_json(checkpoint, state)
            if state['status'] != 'continue':
                return state
        return state
    finally:
        lock.unlink()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir', type=Path, required=True)
    parser.add_argument('--task', required=True)
    parser.add_argument('--max-episodes', type=int, default=2)
    parser.add_argument('--timeout', type=float, default=10.0)
    parser.add_argument('worker', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    worker = args.worker[1:] if args.worker[:1] == ['--'] else args.worker
    result = run(args.run_dir, args.task, worker, args.max_episodes, args.timeout)
    print(json.dumps(result, ensure_ascii=False))
    if result['status'] == 'blocked':
        raise SystemExit(2)

if __name__ == '__main__':
    main()
