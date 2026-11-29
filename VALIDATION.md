# Publication validation

## Correction of source classification

The expanded historical case studies were incorrectly placed in this repository. Their source archive concerns Strata research. They have been withdrawn as architecture evidence and preserved in Strata LLM Lab. The [correction notice](research/historical-case-studies.md) retains the old address and explains the scope.

Earlier read-only review accepted that expansion but missed the classification error. Its approval does not establish the corrected content's completeness. The reference runner and its tests are unchanged. Tests reported below concern the reference software, not the withdrawn Strata cases.

The correction passed the publication scan for sensitive-data patterns, syntax, relative links and English narrative. Manifest verification checks the packaged file bytes. These checks do not validate the architecture's performance or prove that historical observations are complete.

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
