# Reference example contract

The reference is a new, small educational implementation. It has no model-specific code and intentionally differs from historical VeniceCLI where a safer or simpler demonstration is useful.

## Worker interface

The runner starts the supplied argument list without a shell and appends `--input <file> --output <file>`. The worker receives:

```json
{
  "sequence": 1,
  "task": "Inspect the fixture.",
  "previous_summary": "No previous episode."
}
```

The worker must write exactly these result fields:

```json
{
  "sequence": 1,
  "status": "continue",
  "summary": "The fixture was inspected.",
  "next_task": "Write the fixture report."
}
```

The runner checks the sequence, permitted status, bounded text, and required next task. It commits a validated result with a temporary file and replacement. This protects readers from a partially written checkpoint in normal operation; it is not a full transactional filesystem or a guarantee against every power-loss scenario.

## Execution and failure

- Each episode starts a new subprocess.
- A finite episode limit is mandatory; the command has a finite default.
- A `STOP` file in the run directory prevents the next episode from starting. It does not asynchronously cancel a running worker.
- An exclusive lock file blocks another runner using that directory. A crash can leave the lock behind; inspect process and work state before manual recovery.
- A failed, timed-out, missing, or malformed worker result blocks the checkpoint and does not advance the last committed sequence.
- An existing uncommitted episode directory prevents silent replay.
- Re-running a completed or blocked checkpoint returns that state; it does not silently retry uncertain effects.

The `continue` status after reaching the episode limit is not task completion. A zero command exit code means the invocation completed normally, not that the underlying task has been independently accepted.

## Limits

The example trusts the local run directory and worker. It is not a security sandbox. Workers run with the caller's permissions, and the timeout only handles the direct subprocess; descendants and external side effects require separate supervision. It has no provider cancellation guarantee, token/cost enforcement, cross-machine lock service, automatic stale-lock recovery, or semantic quality grader.

The example does not expose an automatic unblock switch. Resolving a blocked or uncertain episode requires inspection and an explicit recovery decision. Use a separate run directory for a new independent experiment rather than deleting unknown work.
