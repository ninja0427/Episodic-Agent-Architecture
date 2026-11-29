# Architecture

## The lifecycle

The outer runner is ordinary code. It decides which project can start, starts an agent CLI child process, observes its termination, and applies stop, duration, or scheduling conditions. The agent process is temporary; the task record, output artifacts, decisions, and evidence persist outside it.

The historical VeniceCLI launch path starts `main.py --project <project> --auto`. It does not pass `--restore`. Startup constructs a new orchestrator and reads the project's current context. The auto path performs one work cycle and returns. A cycle can collect multiple newly pending instructions, so **one instruction is not necessarily one process**. [E01–E03]

The model service is a separate lifetime. The same remote API or loaded local model may serve many agent processes. Resetting a Python process neither clears server caches nor guarantees fresh GPU state.

## What crosses the boundary

Historical context reconstruction reads the current handoff, core documentation, project knowledge, a length-limited decision ledger, and a mix of always-loaded guidance and an index of other knowledge. It does not mean that every historical conversation is loaded again. [E03, E05]

The implementation also saves a session JSON archive with bounded conversation history for explicit restoration. That archive and the next automatic episode's input are different things. `--restore` is an explicit history-restoration path; it is not the default automatic launch. A public implementation should distinguish:

| State | Role |
|---|---|
| Task ledger | What was requested, attempted, blocked, or accepted |
| Handoff | Current objective, verified result, remaining work, and source pointers |
| Artifacts | Actual files or outputs produced |
| Evidence | Tests, observations, and references supporting a result |
| Conversation archive | Optional investigation/restoration material; not automatically next-episode context |

Summarization is a lossy operation. A fresh process is only useful if it receives sufficient, correct state. Version the handoff, keep the original evidence reachable, and make unresolved facts explicit.

## Separate progress from success

A process exiting, a cycle counter advancing, or `last_order` changing proves an execution/state event. It does not prove the intended artifact exists or passes its acceptance criteria. The inspected implementation can advance its order marker on some skipped/escalated paths. A marker is therefore not a semantic success certificate. [E02, E05, E06]

The public reference uses worker-reported `continue`, `complete`, and `blocked`. It checks record shape and episode identity, but **does not independently grade the worker's claim of completion**. A production adapter must attach task-specific evidence checks before treating a report as accepted.

## Stopping and recovery

Historical VeniceCLI offers a finite round option, a stop marker, and a child-process watchdog. Its default outer loop is unbounded. During a round, a stop marker prevents additional launches while current children can finish. The watchdog attempts to kill the recorded child; it is not evidence that an entire descendant process tree has terminated. [E01]

The inner implementation also detects repeated identical output and repeated truncation. Exact text repetition detection does not catch every semantic loop, and a finite call count is not a hard monetary bound. Some safety counters can reset during context-management operations. These mechanisms must be documented at their actual scope.

If an agent performs a side effect and crashes before committing the handoff, replay may duplicate that side effect. A production system needs operation identifiers, outcome inspection, or idempotent interfaces where appropriate. Process isolation alone does not provide exactly-once execution.

## Independence from a model or backend

The architectural boundary is the worker contract, not a particular model. A worker may call an API, use an already loaded local model, or run a deterministic fixture. Compatibility still has to be implemented and tested per adapter. This repository's reference includes only the fixture; it does not claim tested support for every CLI or provider.

The [Strata collection](https://github.com/ninja0427/strata-llm-lab) provides related transport, document-reading, and local-resource findings. Its runtime timings are not measurements of this architecture's benefit.
