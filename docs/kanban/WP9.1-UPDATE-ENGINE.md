# WP9.1 — Controlled Kanban Update Engine

## Scope

`tools/kanban_update.py` provides a controlled command-line update path for an existing task or milestone. It is deliberately limited to existing record fields. It does not create or delete records, change IDs, commit, push, merge, or expose a write API to the dashboard.

The canonical files remain:

- `docs/kanban/tasks.json`
- `docs/kanban/milestones.json`
- `docs/kanban/history.jsonl`
- `docs/PROJECT_KANBAN.md` (generated output)

## Safeguards

1. Acquires an exclusive process lock under Git metadata (`.git/voyentra-kanban-state/update.lock` in a standard repository).
2. Recovers any pending transaction before accepting another update.
3. Requires the exact expected prior field value (optimistic concurrency) and rejects no-op updates.
4. Restricts editable fields to the existing task/milestone schemas; IDs and task milestone assignment are immutable.
5. Keeps proposed records at `NOT_STARTED` until authority is explicitly changed.
6. Requires approval evidence to promote a task to `APPROVED`; for tasks, the references must already exist in the task evidence register.
7. Requires completion evidence and an exact list of all task acceptance criteria declared verified. Completion evidence references must already exist in the task evidence register. Grouped summary records cannot be independently completed.
8. Requires an approved milestone and explicit evidence references before milestone completion. Formal milestone review remains a human governance responsibility.
9. Builds a staged repository copy, appends the event, runs the structural validator and baseline/history replay validator, and invokes the accepted canonical Markdown renderer before touching live canonical files.
10. Writes a durable transaction journal containing before/after images. Registers and generated Markdown are written first; atomic replacement of `history.jsonl` is the transaction commit marker. Recovery rolls back before the marker or rolls forward after it.
11. Uses atomic file replacement and fsync for transaction files/directories.

## Commands

Run from the repository root.

### Recover an interrupted transaction

```bash
python tools/kanban_update.py recover
```

### Update a task field

Example: update the notes field on `M2.01`, which currently has no `notes` value:

```bash
python tools/kanban_update.py update \
  --record-type TASK \
  --record-id M2.01 \
  --field notes \
  --expected-value-json null \
  --value-json '"Operational note"' \
  --reason 'Record the verified operational note.' \
  --actor 'Raheem' \
  --evidence-json '["docs/kanban/WP9.1-UPDATE-ENGINE.md"]'
```

Values are JSON, not shell-native values. For strings, include JSON double quotes. For arrays/objects, provide valid JSON.

### Complete an approved task

The user must first ensure all acceptance criteria are genuinely met and the evidence references are already present in that task's `evidence` array. Supply the full acceptance-criteria list as JSON:

```bash
python tools/kanban_update.py update \
  --record-type TASK \
  --record-id TASK_ID \
  --field status \
  --expected-value-json '"IN_REVIEW"' \
  --value-json '"COMPLETE"' \
  --reason 'All acceptance criteria independently verified.' \
  --actor 'Raheem' \
  --evidence-json '["tests/path/to-report.txt"]' \
  --verified-criteria-json '["Acceptance criterion one.","Acceptance criterion two."]'
```

Do not use a completion command as a substitute for actually reviewing the evidence. A successful command proves the supplied checks and references passed the engine's controls; it does not independently prove the underlying work is correct.

## Recovery model

The transaction journal is stored under Git metadata and is not part of the project working tree. If the process stops before the history commit marker, recovery restores the before-images. If the event is present in history, recovery restores the after-images for the registers and generated Markdown. The engine never removes or rewrites a committed history event.

If the history file is externally changed while an interrupted transaction is pending, recovery fails closed and requires manual investigation. Do not delete transaction journal files to bypass this safeguard.

## Known limitations / next work

- No task/milestone creation or deletion; immutable baseline ID sets remain enforced by the post-transition validator.
- No dashboard write endpoints; dashboard remains read-only.
- No automatic Git commit, push, merge, or branch operation.
- No role-based identity or authentication layer. `--actor` is an audit label, not authentication. The command must remain a trusted local operator tool until access control is implemented.
- The engine uses schema-valid field values and ADR-0004 governance checks; a complete status-transition matrix has not been specified by the accepted source documents and is not invented here.
- The user remains responsible for the truth of acceptance-criteria verification and milestone approval evidence.
