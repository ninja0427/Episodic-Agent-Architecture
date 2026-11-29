# Inspect an episode boundary without an AI account

This walkthrough uses a deterministic fixture worker. It demonstrates process boundaries and explicit handoff, not AI quality, token savings, or real-world agent reliability.

## Get a separate copy

Install Git and Python 3.10 or later. Only Python's standard library is needed.

```sh
git clone https://github.com/ninja0427/Episodic-Agent-Architecture.git
cd Episodic-Agent-Architecture
git rev-parse HEAD
python --version
```

If your Python executable is `python3`, replace both occurrences of `python` in the runner command below. Keep the commit and Python version for your report. Cloning needs a network connection; the fixture and checks do not use a model, GPU, account, or remote API.

## Run and inspect the fixture

Use a new run-directory name for a new experiment. The following path is separate from the README demo:

```sh
python reference/episodic_runner.py --run-dir runtime/community-demo --task "Inspect the fixture and write a report." --max-episodes 2 -- python examples/mock_worker.py
python -m unittest discover -s tests -v
python tools/verify_manifest.py
```

Inspect these files in an editor:

- `runtime/community-demo/checkpoint.json`: expect `sequence: 2` and `status: complete` for the normal fixture.
- `runtime/community-demo/episode-0001/worker-instance.txt` and `episode-0002/worker-instance.txt`: the fixture should have written different invocation identifiers.
- `runtime/community-demo/episode-0002/input.json`: the previous summary should be `The fixture was inspected.` and the task should be `Write the fixture report.`.

The fixture's `complete` status is not an independent grade of an AI-generated answer. The tests should end with `OK`; the manifest check should report that the listed files match. If an attempt fails or stops early, retain its directory and report the result. Do not delete uncertain work merely to get a successful rerun.

## Optional failure case

Use another unused directory:

```sh
python reference/episodic_runner.py --run-dir runtime/community-crash --task "Inspect the fixture." --max-episodes 2 -- python examples/mock_worker.py --mode crash
```

The runner should record a blocked checkpoint without advancing a completed episode. A nonzero exit is expected in this case. Inspect the checkpoint and the retained episode files. This tests a direct fixture-worker failure; it does not test cancellation of descendants or remote requests.

## Tell us what was clear or missing

Use a [reproduction report](https://github.com/ninja0427/Episodic-Agent-Architecture/issues/new?template=reproduction-report.md) for the walkthrough, failed checks, or confusing handoff behavior. Use a [usage report](https://github.com/ninja0427/Episodic-Agent-Architecture/issues/new?template=usage-report.md) if you applied a design or protocol to a real task. A GitHub account is needed to open an issue.

Include the commit, environment, commands, expected and actual outcomes, and redacted excerpts. Identify a real-model experiment separately from this fixture. Read the [reference limits](reference-example.md) before adapting it to a real worker: that worker runs with your permissions and can have external effects. Use the [evaluation protocol](../research/evaluation-protocol.md) before making comparative quality or cost claims.

The [maintainer walkthrough check](../validation/walkthrough.md) records the environment in which these instructions were checked. Your report should name your own tested environment.
