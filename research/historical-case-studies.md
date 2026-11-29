# Historical cases: records, tool contracts and recovery

An episode starts a fresh agent CLI process, but it still depends on the correctness of persistent records and tool interfaces. These historical cases explain why those boundaries matter. They do not measure an advantage over a continuous agent. The outer runner may loop, and the model server may remain alive.

## The record has to exist

An archived VeniceCLI prompt told workers that the CLI recorded the cycle ledger automatically. At the time, it recorded the selected models but did not append a cycle outcome. A worker's attempt to compensate was blocked. The later cycle path derived its ledger entry from the same completion field used by the status file. That provides a recording route; artifact acceptance still needs separate evidence.

The notes also recorded five automatic session resets after accumulated input exceeded 300,000 tokens within a cycle. Repeated reads after truncated responses led to deduplication for matching read arguments. That rule was not a general license to deduplicate writes. Neither observation measures the benefit of fresh episodes, current loop frequency or current cost.

## Tool contracts across episodes

The historical parser recognized a basic read tag but ignored the form with range arguments, leaving the caller without a result. A later delegation correction changed a shared mapping and two model-specific paths.

The retained logs associate DeepSeek completions with `stop`; their observed `tool_calls` events belonged to Kimi. The original earlier DeepSeek response and a post-fix DeepSeek live trace are unavailable. The later correction therefore does not establish the original cause or live recovery. A fresh process cannot fix an incompatible receiver.

## Resume a saved operation

In an October 25 custom Strata CLI test, a saved run opened from another working directory, recovered its workspace and conversation, and did not repeat the recorded write or command. The design blocks operations whose external effects remain unknown until their outcome can be checked.

This was a separate local test from the PDF handoff into a new session and from later same-OS-process history reopening. Combining those results would hide the process and state boundary that each actually tested. None establishes a general exactly-once guarantee.

## Recovering a saved tool request in a Strata CPU prototype

This was a separate durable-execution prototype. Its CPU tests ran local workers using synthetic provider responses. They made no external inference requests and loaded no model. They are not results from this repository's reference runner.

The prototype recorded intent before provider work or tool execution. If an owner disappeared with an operation's external effect unresolved, its reservation stayed held for reconciliation. A trusted, complete API response with missing usage followed a different path: the test policy released the API slot and consumed the full reservation. Local resource release required separate evidence. These are state and accounting rules, not measurements of provider billing or capacity.

The recovery case began after the complete provider response was saved and before any tool intent existed. One test cancelled the pending call, preserved the original messages and ran no tool. Another transferred ownership, ran the one pending tool and made one new follow-up request through the synthetic transport, without replaying the earlier provider exchange. Unknown tool effects remained outside this transfer path.

An earlier adapter checked only the currently installed tool schema. The saved request could have offered a narrower schema. The revised adapter's preserved review describes checks of the original request and context hashes, agreement of tool definitions, comparison of the sent and current definitions, and argument validation against the saved schema. A CPU negative case used an argument allowed only by the broader definition: zero tool callbacks, zero follow-up requests, and pending state retained for reconciliation. The exact revised sequence is supported by its archived review and test results; it is not presented as freshly executed code here.

A separate review reconstructed five complete synthetic responses from storage. An earlier version had saved hashes without enough response bytes to reconstruct them. Other corrections separated databases sharing a job ID and forwarded child depth. Partial JSON after an interrupted remote read and production recovery remained unverified.

## A delivery claim is not a receipt

Static review of a report sender found that an interruption after the inbox write and before its delivery record could permit another copy on restart. The revision wrote an exclusive, flushed claim before creating the inbox file and inspected existing claims on restart. A claim records reservation or attempted sending; confirming delivery still requires checking the destination artifact.

## Shared knowledge versus work state

The later design shares versioned skills and lessons across child lines while binding each submitted job to the configuration it read. Conversation, work state and mutable cache remain separate. Changes to shared files can invalidate a pinned experiment even when the model settings stay constant. Checking only hashes of known files can miss newly added files; path inventory and bytes are separate checks.

The historical plan changed from separate primary models to a shared coordinator. It describes design and scoped CPU work, not a completed multiprocess rollout. Persistent knowledge can be shared without treating every earlier conversation as current work state.

## Evidence and reuse

[Historical source hashes](../evidence/historical-sources.json) identify the retained originals. Public prose omits private messages, account information and operational instructions. [Strata's expanded findings](https://github.com/ninja0427/strata-llm-lab/blob/main/research/expanded-findings.md) give the wider failed attempts and limits, especially S09 and S16–S19, O04–O08 and O13–O16.

For a future comparison, hold task inputs and tool contracts constant, record external effects separately from text completion, and compare continuous execution with fresh episodes using the [evaluation protocol](evaluation-protocol.md). The current historical record establishes engineering cases and design constraints, not general superiority.
