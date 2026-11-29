# 2026 findings: continuity outside the agent process

This report separates code inspection, historical operational notes, and the new publication example. Source IDs refer to [the evidence map](../evidence/code-map.md). It is not a claim of inventing subprocess isolation, checkpoints, or workflow scheduling.

## Fresh episodes require a usable external record

VeniceCLI was designed around a fresh CLI subprocess for each work cycle. The inspected launch path, startup, and context-loading code support this description. Selected project records form the working context; saved conversation history is available through an optional explicit restore path. [E01–E05]

The design motivation was to avoid carrying stale, accumulated conversation through indefinite autonomous work. That motivation is not itself evidence that episodic execution improves answer quality. The relevant question is whether the next process receives enough current state without inheriting irrelevant history. Missing decisions and misleading summaries can defeat the design.

## Duplicate launch is not parallel progress

Historical operating notes describe duplicate launches for the same project being skipped by the project lock while the surrounding loop still appeared active. An empty or delayed output log was also not reliable evidence that no work had occurred. [E06]

The transferable lesson is to record distinct events: launch requested, launch accepted, process started, artifact changed, validation completed, and task accepted. Earlier notes treated the cycle ledger as an authority for cycle progress. The later core rule correctly separates that progress event from real source changes and accepted results. Both statements can be retained by naming their different scopes.

## Stopping a parent can leave work running

The archived notes warn that killing the outer runner can leave its CLI child alive. The inspected watchdog attempts direct child termination, and the stop marker primarily prevents future launches. Neither establishes immediate cancellation of all descendants or remote requests. [E01, E06]

Resource cleanup should therefore be verified independently. A PID may be reused, a model server can outlive an agent, and a network request can continue after the local caller exits. The Strata research separately tracked these distinctions in its controlled trials; those trials are not a general guarantee for VeniceCLI.

## Shared state can lose updates

A historical read-modify-write operation prepended a lesson and rewrote the whole shared Markdown file. Concurrent writers could overwrite one another's changes. The archived remedy combined a lock with replacement of a temporary file. Its concurrency exercise reported all expected lines preserved. [E07]

The original note also described a fallback that could proceed without the lock if acquisition failed. That is a residual lost-update risk, not a strict concurrency guarantee. The new reference does not copy that fallback: it refuses a competing run-directory owner. These are different behaviors and should not be conflated.

## Stable guidance and changing context have different lifetimes

The context research examined where fixed guidance, changing time/status, and retrieved memory were placed in requests. Changes near the start of a cached prefix can change reuse. The actual effect depends on the provider, model, request serialization, and cache reporting. The old note's per-model observations are not current compatibility claims. [E08]

The research also distinguished the user's stored utterance from the augmented content sent for that request. If reconstruction changes a previous turn, that turn may need reprocessing even when an earlier prefix remains reusable. A record of a cache hit is not a measured bill reduction, and a lower token count is not proof of equal task quality.

## Bound deliberation by a decision stage

Related council work found that critique alone could leave contradictory proposals unresolved. The response was a defined ruling stage: inspect each objection, record accept/reject/defer, separate assumptions from decisions, and produce the final summary from that decision record. It did not simply add more debate rounds. [E09]

This is adjacent workflow research. The original private business cases are not republished, and their scores are not presented as episodic-architecture benchmarks. The reusable contribution is the explicit decision record and the distinction between more discussion and a resolved decision.

## Transport and tool contracts still matter

A fresh process does not repair a model/client interface mismatch. Historical DeepSeek/Venice tool-call issues and the later local Strata client were different paths. Success in the newer local path did not retroactively fix the older failure. The Strata research also rejected treating incomplete streams or silently repaired JSON as successful tasks. [Related Strata report](https://github.com/ninja0427/strata-llm-lab/blob/main/research/2026-report.md)

The general requirement is to carry failure state into the next episode rather than erase it. An incomplete operation should be marked uncertain or blocked until its actual effect is checked. A small local example can demonstrate this state transition without pretending to validate every remote tool.

## What remains unmeasured

No controlled, matched task study in this release establishes that restarting the agent reduces cost, improves accuracy, or prevents all loops. The new fixture tests verify software mechanics, not model intelligence. Historical operational notes are evidence of encountered problems and design changes; their private raw logs are not a public benchmark corpus.

The next useful study compares episodic and persistent execution with the same tasks, model, tools, budgets, acceptance criteria, and starting state. It should include failed tasks and the cost of handoff preparation, not just successful examples. [Evaluation protocol](evaluation-protocol.md)
