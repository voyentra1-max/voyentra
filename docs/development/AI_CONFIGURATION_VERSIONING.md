# AI Configuration Versioning

**Status:** Initial operating policy
**Owner:** Principal Technology Architect
**Applies to:** AI prompts, model settings, tool permissions, and output schemas

## Purpose

Changes to AI behavior must be reviewable, reproducible, and reversible. An AI response must be traceable to the configuration that produced it, while credentials and unnecessary customer data remain outside version-controlled configuration.

## Version-controlled configuration

When an AI capability is implemented, keep its behavior configuration in the repository alongside its code. Use a capability-specific directory, for example `config/ai/<capability>/`, with a manifest and prompt or policy files. Each released configuration has an immutable identifier; a changed prompt, model setting, tool permission, or output contract creates a new identifier. Do not edit a released version in place or select a floating `latest` version in a deployed environment.

The manifest must identify:

- Configuration ID and schema version.
- Capability and intended use.
- Provider and model identifier, plus non-secret generation settings.
- Prompt and policy file paths and content hashes.
- Permitted tools and the output schema version.
- Lifecycle state and compatibility notes.

Credentials, API keys, and environment-specific endpoints belong in the approved secrets and environment configuration. They must not appear in manifests, prompts, fixtures, logs, or evidence.

## Change and release controls

1. Change configuration in a pull request with a short rationale, expected behavior change, and compatibility impact.
2. Validate the manifest against a versioned schema and run focused tests for configuration parsing, output validation, and tool permissions.
3. Require the repository's backend and frontend CI checks to pass. Add AI-specific checks when the AI runtime is introduced; do not claim such checks exist before then.
4. Pin each environment to an explicit configuration ID. Promote the same reviewed configuration artifact between environments; environment-specific secrets remain separate.
5. Record the configuration ID with AI execution metadata and relevant audit records. Do not log raw prompts, credentials, or unnecessary personal data.
6. To roll back, repin the environment to a previously released ID and verify health. Preserve the prior version and its evidence for traceability.

AI output remains untrusted input: validate it against the declared schema and enforce authorization and business rules in application code. AI configuration cannot grant permission to mutate bookings, payments, or other transactional records.

## Current implementation boundary

This repository has no AI execution module or configuration catalogue yet. This policy defines the controls to apply when an approved AI capability is added; it does not add model credentials, select a provider, enable inference, or claim runtime version enforcement. Implement the manifest schema, loader, CI validation, and execution audit fields with the first AI capability, using a separate reviewed change if that capability introduces new infrastructure or data handling.

## Evidence and completion

The initial policy is recorded in the canonical Kanban evidence for M2.15. M2.15 remains in progress until a concrete AI capability uses immutable configuration IDs, tests demonstrate selection and validation behavior, and the release and rollback path is verified. Reassess this policy through an ADR if runtime requirements call for configuration editing outside the repository or live experimentation.
