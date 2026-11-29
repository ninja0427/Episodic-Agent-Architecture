# Maintainer walkthrough check

Checked on 2026-11-29 with Windows and Python 3.10.11, using the documented [CPU-only walkthrough](../docs/try-it.md).

- The normal fixture ended at sequence 2 with status `complete`.
- The two worker invocation identifiers differed. The second input carried the first summary and the expected next task.
- The crash fixture returned exit code 2 and left a `blocked` checkpoint at sequence 0.
- `python -m unittest discover -s tests -v`: all eleven lifecycle tests passed.
- No AI model, GPU, remote API, or production VeniceCLI cycle was run.

This is an author-side check, not an external reproduction report or a comparison of AI quality or cost. It checks direct fixture behavior, not cancellation of descendants or remote effects. Hash verification is available through `python tools/verify_manifest.py` after publication.
