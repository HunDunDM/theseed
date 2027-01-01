---
name: upgrade
description: Review or explicitly upgrade the adopted revision of The Seed through Management. Use when evaluating a new architecture revision or migrating private Skills.
---

# Upgrade The Seed

Treat an evaluation as read-only. An explicit upgrade request from the Admin is required to change the adopted revision.

1. Read the current source, exact revision and live Skills from Global Shared Data. Identify the requested target and verify its exact revision separately. Leave active copies untouched during review.
2. Compare the specifications and bootstrap guides. Identify incompatible changes, affected Machines and required migrations. Compare changed templates against both the previous originals and private Skills. Preserve local edits, additions and deliberate removals. Present optional adoptions separately.
3. Before applying, confirm the scope of any unresolved migration choices. Preserve the previous revision, index and affected private files for rollback. Refresh shared data and reconcile intervening changes.
4. Stage and verify the selected revision, then apply only agreed migrations and publish the updated source and revision. Have Operators refresh their local copies. Track unreachable Machines separately.
5. Check that a fresh management session can resolve the new revision, the same Workspace identities and usable live Skills. If validation fails, restore the affected records and files from the previous state without overwriting unrelated work. Report the effective revision, pending Machines and remaining recovery steps.
