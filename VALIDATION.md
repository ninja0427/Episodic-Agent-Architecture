# Publication validation

## Expanded historical case studies

The revision adds source metadata and historical cases involving cycle records, tool parsing, saved-run recovery, shared inputs and a separate Strata CPU prototype. It does not change the reference runner or add historical prototype results to the reference runner's tests.

For this revision, `python -m unittest discover -s tests -v` passed all eleven existing tests. Publication preparation also checked English prose, relative links, JSON syntax, sensitive-data patterns and selected source hashes. These are publication and CPU checks; no live VeniceCLI cycle, model, paid API or GPU experiment was run.

Separate read-only review accepted the expanded cases and their source correspondence. The review checked the distinction between Venice observations, the historical Strata prototype and the new reference runner. Publication review is not independent reproduction of a model experiment.

## Checks run for this release

Environment: Windows, Python 3.10.11. The reference uses deterministic subprocess fixtures. No model, GPU, provider account, or API request was used.

| Check | Result | Scope |
|---|---|---|
| `python -m unittest discover -s tests -v` | 11 passed | Fresh worker invocations, explicit handoff, bounded continuation/resume, crash, malformed output, timeout, lock, STOP, uncertain prior attempt, and input validation |
| README command | Completed with `sequence: 2`, `status: complete` | Fixture behavior only |
| Python/JSON parsing and relative links | Checked before publication | Structural validity |
| Public-tree scan | Checked before publication | Secret patterns, private paths, account/device identifiers, unexpected binaries, and English narrative |

The [test output](validation/unit-tests.txt) is retained. The synthetic worker's `complete` is not a measurement of AI task quality. These checks do not validate process-tree cancellation, power-loss recovery, remote side effects, or provider interoperability.

## Historical evidence

The architecture description is grounded in inspection of the identified VeniceCLI files and archived operational notes. No production VeniceCLI cycle was run for this publication. Historical observations and the newly written reference implementation are explicitly distinguished.

## Independent review

A separate read-only reviewer inspected the historical lifecycle, context-loading, persistence, and stopping code. It identified limits on task/process equivalence, immediate stopping, progress markers, and hard resource bounds. Those limits are reflected in the documentation. Final review status is recorded below when the final artifact set is checked.

Final artifact review: accepted for publication within the documented scope by the separate read-only reviewer. The historical descriptions were checked against the identified source files, including bounded saved history and the automatic-cycle exit path. The review did not run a production VeniceCLI cycle, measure model quality/cost, or verify the later GitHub push.

## Integrity

`PUBLICATION-MANIFEST.json` records LF-normalized public files and excludes itself, `.git`, runtime output, and caches. `python tools/verify_manifest.py` verifies the listed file hashes. It does not verify the truth of historical claims.
