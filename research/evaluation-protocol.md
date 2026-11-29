# Evaluation protocol

This is a proposed protocol, not a completed study.

## Compare like with like

Use the same task set, model/version, prompts, tool permissions, environment, input data, starting artifacts, and total resource budget. Compare a persistent-agent condition with an episodic condition. State exactly what crosses the episode boundary. Counterbalance task order and account for model-server and prompt-cache state separately from client-process lifetime.

## Measure the complete work

Record task acceptance against an independent rubric, artifact correctness, omitted requirements, repeated operations, unplanned retries, wall time, input/output/cached tokens where actually reported, actual provider usage where available, and handoff construction/reading cost. Do not infer monetary savings from token changes without the relevant pricing and usage basis.

Distinguish worker exit, transport completion, syntactically valid output, accepted task completion, and verified resource release. Count blocked and incomplete tasks in the denominator. Preserve failures and do not silently retry only the losing condition.

## Exercise failure boundaries

Include malformed handoff, missing evidence, worker crash before output, crash after a side effect but before commit, timeout, duplicate launch, stale lock, stop between episodes, ambiguous tool outcome, and disagreement between the summary and actual artifacts. Test whether the next episode repeats an uncertain action or asks for evidence.

## Report uncertainty

Publish the task definitions, raw public-safe observations, test/environment versions, exclusions, and per-task outcomes. A successful synthetic fixture proves mechanics within that fixture; it does not estimate broad agent reliability. Separate current measurements from historical notes. A provider's missing cache or cost field remains unknown, not zero.
