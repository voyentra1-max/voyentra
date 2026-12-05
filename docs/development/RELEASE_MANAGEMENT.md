# Versioning and Release Management

**Status:** Initial operating policy
**Owner:** Principal Technology Architect

## Versioning

Use semantic version tags in the form `vMAJOR.MINOR.PATCH` for repository releases. Until the public API reaches `1.0.0`, releases remain in the `0.y.z` series and breaking changes must be called out explicitly in release notes. Use a pre-release suffix such as `-rc.1` only for a candidate that needs a deliberate validation period.

The Git tag identifies the released source revision and is the authoritative repository release version. The current `0.1.0` values in the Python and JavaScript package metadata are development metadata; update those values together when preparing a repository release. Do not tag an unmerged feature branch or rewrite a published release tag.

## Preparing a source release

1. Confirm the release scope is merged to `main` through pull requests and the required backend and frontend checks pass on the exact source revision.
2. Review included changes and prepare release notes covering user-visible changes, breaking changes, security fixes, configuration changes, and any database migration requirements.
3. Confirm package metadata versions are consistent with the proposed tag and that the repository lockfiles remain valid.
4. Create an annotated `vMAJOR.MINOR.PATCH` tag at the verified `main` commit and publish a GitHub Release whose notes identify the tag and source commit.
5. Verify the published release points to the intended commit. Keep release tags immutable; correct a mistake by publishing a new version and documenting the correction.

Do not publish a customer-facing Production release until the Production environment, controlled deployment path, and rollback procedure are ready and verified under M2.06, M2.07, and M2.12. A source release records a reviewed code revision; it does not imply that the revision has been deployed.

## Release controls

- Required pull request checks remain the quality gate before a release can be tagged.
- No automatic release or deployment is configured at this stage.
- Once release artifacts are built, record their immutable digests and source revision in the release metadata.
- Database changes must use the reviewed Alembic migrations and follow the migration/backup controls established under M2.10.
- A rollback must follow the tested M2.12 procedure; do not assume that reverting application code reverses a database migration.
- Keep credentials and environment-specific values out of release notes and artifacts.

## Current boundary and completion evidence

The repository has no prior tagged product release or Production deployment workflow. This policy establishes the source release procedure only. M2.11 remains in progress until a tagged release is prepared and verified, version metadata and release notes are consistent, and any deployment work is handled by its separate approved tasks.
