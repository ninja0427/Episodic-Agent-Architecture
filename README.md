# Episodic Agent Architecture

**Restart the agent process. Carry the work forward through explicit records.**

This independent 2026 research collection by [ninja0427](https://github.com/ninja0427) documents an execution architecture used in VeniceCLI: an outer, non-AI runner starts a fresh agent CLI process for a work cycle, the process reads the current task records, performs a bounded unit of work, records its outcome, and exits. A later process reconstructs the context needed to continue.

An **episode** is a work cycle. It can contain multiple instructions and model/tool calls. Restarting the agent CLI does **not** mean restarting the inference server or reloading model weights. The architecture is independent of Strata; [Strata LLM Lab](https://github.com/ninja0427/strata-llm-lab) contains the related local-model and workflow research.

```mermaid
flowchart LR
    R[External runner] --> A[Fresh agent process]
    H[Task records and selected knowledge] --> A
    A --> V[Outcome and evidence checks]
    V --> S[Persist explicit handoff]
    S --> E[End this process]
    E --> N[Next episode or stop]
    S --> H
```

## Read the research

| Resource | Purpose |
|---|---|
| [Architecture](docs/architecture.md) | Process boundaries, state, and what an episode means |
| [2026 findings](research/2026-findings.md) | Operational failures, fixes, and unresolved limits |
| [Historical case studies](research/historical-case-studies.md) | Missing ledger writes, tool contracts, saved-run recovery and a separate Strata CPU prototype |
| [Historical source catalog](evidence/historical-sources.json) | Retained source hashes for the expanded cases |
| [Evidence map](evidence/code-map.md) | Source inspection, hashes, and narrow lifecycle excerpts |
| [Evaluation protocol](research/evaluation-protocol.md) | How to test quality, cost, and recovery without assuming the answer |
| [Reference implementation](reference/episodic_runner.py) | A small CPU-only teaching example |
| [Validation](VALIDATION.md) | Checks actually run on this publication |

## Try it and report what happened

Follow the [CPU-only walkthrough](docs/try-it.md) to inspect the handoff between fresh worker processes. Share a [reproduction result](https://github.com/ninja0427/Episodic-Agent-Architecture/issues/new?template=reproduction-report.md) or a [real use case](https://github.com/ninja0427/Episodic-Agent-Architecture/issues/new?template=usage-report.md), including failures. [Contribution guidance](CONTRIBUTING.md) and the [community evidence register](research/community-evidence.md) keep fixture checks, independent use, and unverified claims separate.

## Run the example

Python 3.10+ and its standard library are sufficient. From the repository root:

```sh
python reference/episodic_runner.py --run-dir runtime/demo --task "Inspect the fixture and write a report." --max-episodes 2 -- python examples/mock_worker.py
python -m unittest discover -s tests -v
python tools/verify_manifest.py
```

The worker is a deterministic fixture, **not an AI model**. No API call, GPU, account, or paid service is required. Inspect `runtime/demo/checkpoint.json` and the per-episode inputs to see exactly what crosses the boundary. A completed demo directory is not silently restarted; use a new directory for another independent run.

The reference is newly written for this publication. It demonstrates explicit handoff, finite execution, failure handling, and process boundaries. It is not a stripped copy of the deployed VeniceCLI and does not reproduce all its behavior. See [the reference limits](docs/reference-example.md) before replacing the fixture with a real worker.

## What this research does and does not establish

Source inspection supports fresh CLI subprocesses and reconstruction from selected persistent records in the historical implementation. Operational notes describe duplicate launches, shared-file races, misleading progress signals, and state-management problems. They do not establish a universal improvement in agent quality or cost.

The outer runner itself may loop. A fresh process cannot by itself prevent bad decisions, repeated work, duplicated external effects, or contaminated handoff records. The public design makes those boundaries explicit rather than claiming a loop-free agent.

Original code and documentation here are [MIT licensed](LICENSE). This is an independent project, not an official Venice, Strata, or Anthropic release. [Attribution and scope](NOTICE.md) distinguish historical sources from the new reference implementation.
