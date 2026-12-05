# Voyentra Kanban Task ID Policy

## Purpose
Maintain globally unique, stable identifiers across approved tasks,
proposed roadmap tasks and legacy dashboard references.

## Approved existing identifiers
Existing canonical IDs in docs/PROJECT_KANBAN.md are immutable.
This includes M2.01–M2.16 and M2.06.01–M2.06.06.

## Legacy dashboard identifiers
Existing dashboard IDs are retained in legacy-dashboard-mapping.json.
They are LEGACY_REFERENCE identifiers, not new canonical task IDs.
They must not be reused for newly created tasks.

## New task identifiers
New detailed tasks use namespaced identifiers:

- M1.INFRA.NN
- M2.BA.NN, M2.BIZ.NN, M2.TRAVEL.NN, M2.REQ.NN,
  M2.PROD.NN, M2.ARCH.NN, M2.CODE.NN
- M3.PLAT.NN, M3.IDENTITY.NN, M3.TRAVEL.NN,
  M3.QUOTE.NN, M3.BOOKING.NN, M3.ADMIN.NN
- M4.AIARCH.NN, M4.RESEARCH.NN, M4.RECOMMEND.NN,
  M4.GOVERNANCE.NN
- M5.SUPPLIER.NN, M5.INTEGRATION.NN, M5.BOOKING.NN,
  M5.COMMERCIAL.NN
- M6.COMPANY.NN, M6.LEGAL.NN, M6.TAX.NN, M6.FINANCE.NN
- M7.BRAND.NN, M7.WEB.NN, M7.JOURNEY.NN, M7.SUPPORT.NN
- M8.QA.NN, M8.PERFORMANCE.NN, M8.SECURITY.NN,
  M8.AIQA.NN, M8.RESILIENCE.NN
- M9.PROD.NN, M9.LAUNCH.NN, M9.PILOT.NN
- M10.OPS.NN, M10.MAINT.NN, M10.BUSINESS.NN,
  M10.IMPROVEMENT.NN, M10.CONTINUITY.NN, M10.EOL.NN

NN is a sequential two-digit number within its workstream.
Use additional digits when a workstream exceeds 99 tasks.

## Governance
- Never reuse or renumber an issued task ID.
- Dependencies must reference valid task IDs.
- Legacy mappings must not imply equivalence without review.
- Proposed tasks remain PROPOSED until explicitly approved.
- Existing canonical Markdown remains authoritative for approved status.
- Changes to this policy require review and documentation.
