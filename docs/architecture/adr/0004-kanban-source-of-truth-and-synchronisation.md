# ADR-0004: Kanban Source of Truth and Automated Synchronisation

- Status: Accepted
- Date: 2026-12-04
- Decision Owner: Principal Technology Architect

## Context

Voyentra's project Kanban is a core engineering governance record. It must provide an accurate view of project scope, task ownership, status, dependencies, acceptance criteria, evidence and milestone progress.

The existing Markdown tracker is human-readable but is difficult to update reliably across multiple representations, including the task register, dashboard and Git history.

The rebuilt Kanban introduces structured JSON records and a dashboard. Maintaining independent copies of task status in Markdown, JSON and the dashboard would create a risk of inconsistent information, accidental status changes and incomplete audit history.

The project therefore requires one authoritative data model and a controlled process for changing it.

This decision must preserve existing approved task IDs, historical references, milestone decisions and task statuses. It must also distinguish approved scope from proposed roadmap items.

## Decision

Voyentra will adopt a structured, version-controlled Kanban data model with controlled updates and generated human-readable views.

### 1. Canonical Data Sources

The following files will form the authoritative Kanban data model:

| File | Responsibility |
|---|---|
| `docs/kanban/tasks.json` | Canonical task register, including task IDs, titles, descriptions, status, authority, acceptance criteria, dependencies, ownership and evidence references. |
| `docs/kanban/milestones.json` | Canonical milestone register, including milestone status, authority, objectives, scope and completion governance. |
| `docs/kanban/history.jsonl` | Append-only record of task and milestone changes. |
| `docs/kanban/legacy-dashboard-mapping.json` | Historical mapping of legacy task references to the current register. |
| `docs/kanban/task.schema.json` | Structural validation rules for task records. |

These records must be version-controlled in Git.

The task and milestone registers are separate because task completion and milestone approval are different governance decisions.

### 2. Generated Markdown Tracker

`docs/PROJECT_KANBAN.md` will become a generated, human-readable representation of the canonical Kanban data.

- The generator will derive task and milestone status from the canonical JSON records.
- The generated tracker must retain essential governance instructions, milestone context, decision references and operational guidance.
- Manually maintained governance material must be kept in an appropriate source document and incorporated by the generator where required.
- Generated sections must be clearly identified.
- Direct manual edits to generated output are not authoritative and may be overwritten.
- The generator must be deterministic: identical source data and generator version must produce identical output.

The Markdown tracker is a reporting view, not a second source of truth.

### 3. Change History and Auditability

`docs/kanban/history.jsonl` will contain append-only change events.

Each event must record, as applicable:

- Unique event identifier.
- Timestamp in UTC.
- Affected record ID and record type.
- Previous and new values.
- Change reason.
- Evidence or acceptance reference.
- Actor or responsible identity.
- Related Git commit or pull request reference when available.

Existing history events must never be silently rewritten or deleted.

Corrections to historical information must be recorded as new events that explain the correction. Schema or event-format changes must preserve the ability to interpret earlier records.

### 4. Controlled Task Updates

Task status changes must use a controlled update process rather than direct dashboard editing.

The update process must:

1. Load and validate the relevant canonical record.
2. Check the current record revision or expected previous state to prevent stale updates.
3. Verify that required acceptance criteria are satisfied.
4. Require appropriate evidence for completion.
5. Record the reason and actor.
6. Append a history event.
7. Update the canonical register.
8. Regenerate the Markdown tracker.
9. Validate all affected records and generated output.
10. Report the resulting change and validation outcome.

Updates must be atomic or recoverable. A failed validation or write must not leave the register, history and generated tracker in a misleading partially updated state.

The update process must reject invalid status transitions and changes to proposed scope that have not received the required approval.

### 5. Completion and Approval Controls

- A task cannot be marked COMPLETE solely because a user selects a dashboard status.
- Completion requires its defined acceptance criteria and supporting evidence.
- Evidence must be sufficiently specific to verify the claimed result.
- A task's authority must not be changed implicitly by a status update.
- Proposed tasks remain proposed until explicitly approved through project governance.
- Milestone completion requires an explicit milestone review and approval.
- Completion of all child tasks must not automatically approve or close a milestone.
- Grouped summary records must remain distinguishable from independently verified tasks.

The update workflow must preserve the distinction between task completion, milestone completion and formal milestone approval.

### 6. Dashboard Behaviour

The Kanban dashboard will:

- Read its data from the canonical JSON registers.
- Display approved and proposed scope distinctly.
- Show task and milestone status from their authoritative records.
- Display relevant acceptance criteria, dependencies, evidence and history.
- Refresh automatically when canonical source files change.
- Initially operate in read-only mode.

A future controlled update interface may be introduced only after the update engine, validation, audit history, access controls and failure handling have been implemented and tested.

The dashboard must never independently become a source of truth.

### 7. Git and Change Control

Git remains the authoritative version-control and review mechanism for Kanban changes.

- Changes must be made on an appropriate feature branch.
- Canonical records, history events, generator output and relevant tests must be committed together.
- Pull requests must describe the reason for the change and provide relevant evidence.
- CI must validate JSON schemas, identifiers, dependencies, status rules, history integrity and generated Markdown consistency.
- Existing branching, pull-request and review requirements remain applicable.
- Direct commits to the protected project baseline must not be introduced as a shortcut.
- The update workflow must not automatically merge changes into the main branch.

The initial implementation will not create an automatic Git commit for every task update. It will prepare a validated change set for review and commit through the established Git workflow.

Git history and the append-only Kanban event log serve complementary purposes: Git records repository revisions, while the event log records the meaning and context of individual Kanban changes.

### 8. Validation and Recovery

The implementation must provide automated checks for:

- JSON Schema compliance.
- Unique and valid task and milestone identifiers.
- Valid dependency references and dependency-cycle detection.
- Valid status and authority values.
- Required completion evidence.
- History event structure and append-only handling.
- Consistency between canonical data and generated Markdown.
- Deterministic Markdown generation.
- Dashboard read-only behaviour until controlled updates are approved.
- Safe handling of interrupted or concurrent updates.

Backups and recovery procedures must be documented before enabling write operations.

No update may silently discard an existing task, historical identifier, evidence reference or governance decision.

### 9. Migration and Compatibility

The migration must preserve:

- All existing legacy task identifiers.
- Existing approved M1 and M2 task statuses.
- The distinction between approved and proposed records.
- Existing milestone decisions and constraints.
- Legacy mappings and their confidence levels.
- Historical context that remains relevant to project governance.

Legacy mappings do not automatically establish equivalence or transfer completion status.

The current Kanban register must be reconciled against the existing approved tracker before the Markdown source-of-truth transition is activated.

The seven M1 grouped summary records must remain explicitly identified as grouped summaries. They must not be represented as seven independently evidence-verified tasks.

### 10. Implementation Sequence

Implementation will proceed in controlled stages:

1. Accept and record this architectural decision.
2. Audit and reconcile the structured task and milestone registers against the approved tracker.
3. Finalise task, milestone and history data contracts.
4. Implement schema and cross-record validation.
5. Implement deterministic Markdown generation.
6. Introduce the append-only history mechanism.
7. Implement the controlled task update command and recovery safeguards.
8. Add automated tests and CI validation.
9. Validate dashboard integration and automatic refresh.
10. Migrate the Markdown tracker to generated output after acceptance testing.
11. Document the operating procedure and complete a formal handover.

The dashboard remains read-only until the controlled update mechanism has passed its acceptance tests.

## Alternatives Considered

### Markdown as the sole source of truth

This preserves the original workflow but makes structured validation, automated updates, dashboard integration and reliable change history more difficult.

Rejected.

### Independent Markdown, JSON and dashboard records

This allows each representation to be edited separately but creates multiple competing sources of truth and a high risk of divergence.

Rejected.

### Dashboard as the source of truth

This makes status changes convenient but creates unacceptable risks if changes bypass evidence, approval, validation and audit controls.

Rejected.

### Structured JSON with generated Markdown and a controlled update process

This provides machine-readable authoritative records, a human-readable tracker, validation, audit history and a clear path to dashboard automation.

Accepted.

## Consequences

### Positive

- One authoritative source for task and milestone status.
- Consistent dashboard and Markdown representations.
- Better traceability from requirements and acceptance criteria to completion evidence.
- Append-only task change history.
- Reproducible generated documentation.
- Git-based review and auditability.
- Reduced risk of accidental or unauthorised status changes.
- A foundation for future controlled dashboard editing.

### Trade-offs

- Additional scripts, schemas and automated tests must be maintained.
- The migration requires reconciliation and acceptance testing.
- The update process is more controlled than editing a Markdown checkbox or dashboard dropdown.
- Git review remains necessary for authoritative changes.
- History and generated documentation introduce additional validation and recovery responsibilities.

## Security Implications

- The dashboard must remain read-only until controlled write operations are approved.
- Any future write interface must enforce authentication and authorisation appropriate to the deployment context.
- Evidence must not expose customer personal data, payment information, supplier credentials or other secrets.
- Secrets and sensitive production data must never be stored in Kanban records or history.
- Update operations must be auditable.
- File writes must be constrained to the intended repository paths.
- Concurrent or stale updates must be detected and rejected safely.
- Git access and repository permissions remain subject to the project's security controls.

## Supersession

This ADR supersedes the previous rule that `docs/PROJECT_KANBAN.md` is the sole authoritative source of task and milestone status.

The transition takes effect only after the canonical registers have been reconciled, the generator and validation controls have passed acceptance testing, and the generated tracker has been reviewed.

Other project governance, branching, security and milestone approval rules remain in force unless explicitly changed by a separate decision.

## Review Conditions

Review this decision when:

- Multiple contributors need concurrent Kanban updates.
- The dashboard is proposed to support direct editing.
- The history format or audit requirements need to change.
- The project introduces an external project-management system.
- New approval, compliance or evidence-retention requirements arise.
- The Kanban data volume or operational complexity requires a different storage mechanism.
