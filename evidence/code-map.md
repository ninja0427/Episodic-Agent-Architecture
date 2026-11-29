# Evidence map

These are source-inspection results, not a newly observed production run. Full source hashes are in [sources.json](sources.json). Private project context, logs, credentials and session archives are not published.

## Lifecycle excerpts

The following individually selected statements are not a contiguous runnable program. Unrelated lines and original comments are omitted. Their source line numbers refer only to the hashed snapshots.

`runner.py:155`

```python
cmd = [PYTHON, "main.py", "--project", project_name, "--auto"]
```

`runner.py:157`

```python
return subprocess.Popen(cmd, cwd=REPO_DIR)
```

`main.py:597`

```python
orchestrator = Orchestrator()
```

`main.py:608`

```python
state = session_manager.load_session(restore_id, project_name)
```

`main.py:626`

```python
if auto:
```

`main.py:627`

```python
rc = run_auto_cycle(project_name)
```

`main.py:628`

```python
sys.exit(rc)
```

## Inspection map

| Source | Inspected responsibility | Limits |
|---|---|---|
| E01: runner.py | New CLI child at launch_squad; run_one_round and main control scheduling | Default outer loop is unbounded; STOP is not immediate tree cancellation |
| E02: main.py | New orchestrator at startup; explicit restore branch; automatic cycle | A cycle may bundle multiple pending instructions; order markers are not artifact acceptance |
| E03: orchestrator.py | Current handoff/core/project records and selected guidance; saved session state | Some inner counters reset; no claim of an absolute per-process cost cap |
| E04: session_manager.py | JSON session persistence and explicit restoration | Archive existence does not mean the next auto episode restores it |
| E05: core design | Fresh-cycle rationale and evidence-based outcome rule | Design intent is not a quality/cost experiment |
| E06: launch operations | Duplicate starts, delayed logs and surviving children | Historical operational account, not a public raw process trace |
| E07: shared-file writes | Locking and temporary-file replacement | Historical lock-failure fallback retained a race risk |
| E08: context placement | Fixed prefix and changing memory/status | Provider-specific observations; current compatibility not tested |
| E09: convergence | Explicit ruling record after critique | Private business examples and their scores withheld |

## Publication boundary

The source snippets establish a narrow code path. They do not demonstrate production reliability, model quality, or universal savings. The new reference implementation has its own [contract](../docs/reference-example.md) and [validation](../VALIDATION.md). Historical private originals are identified for provenance; their hashes alone are not independent public reproduction.
