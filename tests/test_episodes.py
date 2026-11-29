import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('episodes', ROOT / 'reference/episodic_runner.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

class EpisodeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.worker = [sys.executable, str(ROOT / 'examples/mock_worker.py')]

    def test_fresh_processes_and_only_explicit_handoff(self):
        result = runner.run(self.root, 'Inspect the fixture.', self.worker)
        self.assertEqual(result['status'], 'complete')
        first = (self.root / 'episode-0001/worker-instance.txt').read_text()
        second = (self.root / 'episode-0002/worker-instance.txt').read_text()
        self.assertNotEqual(first, second)
        handoff = json.loads((self.root / 'episode-0002/input.json').read_text())
        self.assertEqual(set(handoff), {'sequence', 'task', 'previous_summary'})
        self.assertEqual(handoff['previous_summary'], 'The fixture was inspected.')

    def test_bound_then_resume_committed_record(self):
        one = runner.run(self.root, 'Inspect.', self.worker, max_episodes=1)
        self.assertEqual(one['status'], 'continue')
        two = runner.run(self.root, 'This must not override saved work.', self.worker, max_episodes=1)
        self.assertEqual(two['status'], 'complete')
        self.assertEqual(two['sequence'], 2)

    def test_failure_does_not_advance_or_retry(self):
        result = runner.run(self.root, 'Inspect.', [*self.worker, '--mode', 'crash'])
        self.assertEqual(result['status'], 'blocked')
        self.assertEqual(result['sequence'], 0)
        self.assertEqual(runner.run(self.root, 'Again.', self.worker), result)
        self.assertFalse((self.root / 'episode-0002').exists())

    def test_malformed_result_is_blocked(self):
        result = runner.run(self.root, 'Inspect.', [*self.worker, '--mode', 'malformed'])
        self.assertEqual(result['status'], 'blocked')
        self.assertEqual(result['sequence'], 0)

    def test_timeout_is_blocked(self):
        result = runner.run(self.root, 'Inspect.', [*self.worker, '--mode', 'sleep'], timeout=0.1)
        self.assertEqual(result['status'], 'blocked')
        self.assertEqual(result['sequence'], 0)

    def test_lock_blocks_second_runner(self):
        (self.root / 'runner.lock').write_text('owned')
        with self.assertRaises(RuntimeError):
            runner.run(self.root, 'Inspect.', self.worker)
        self.assertEqual((self.root / 'runner.lock').read_text(), 'owned')

    def test_stop_prevents_new_episode(self):
        (self.root / 'STOP').touch()
        result = runner.run(self.root, 'Inspect.', self.worker)
        self.assertEqual(result['sequence'], 0)
        self.assertFalse((self.root / 'episode-0001').exists())

    def test_uncertain_prior_attempt_is_not_replayed(self):
        (self.root / 'episode-0001').mkdir()
        with self.assertRaises(RuntimeError):
            runner.run(self.root, 'Inspect.', self.worker)

    def test_wrong_episode_output_is_rejected(self):
        with self.assertRaises(ValueError):
            runner.validate_result({'sequence': 2, 'status': 'complete', 'summary': 'x', 'next_task': ''}, 1)

    def test_nonfinite_timeout_is_rejected_before_execution(self):
        for value in (float('inf'), float('nan')):
            with self.assertRaises(ValueError):
                runner.run(self.root, 'Inspect.', self.worker, timeout=value)

    def test_invalid_status_type_is_rejected(self):
        with self.assertRaises(ValueError):
            runner.validate_result({'sequence': 1, 'status': [], 'summary': 'x', 'next_task': ''}, 1)

if __name__ == '__main__':
    unittest.main()
