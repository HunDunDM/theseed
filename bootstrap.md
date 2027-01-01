# Bootstrap

Use the [specification](specification.md) and this guide when the Admin asks to start or resume a system. Keep the current session for Management when possible. An example request is in the [README](README.md).

## 1. Find the starting point

Inspect the supplied location and relevant project or Agent hints. Ask whether a system already exists if unclear. Ask only for missing decisions. Offer concrete defaults together in the user's language.

In the same message, tell the user they can name the Machine, Agent, shared directory and both Workspaces themselves. Offer to brainstorm names if they wish. Accepting the defaults is enough to proceed without a separate naming round.

| Decision | A simple first installation |
| --- | --- |
| Where can you read and update Global Shared Data? | A private folder outside this repository. State how to find it again. |
| Where should local Agents find shared resources? | One local directory. It can contain the shared data itself and a pointer to the adopted specification. |
| Which Machine and Agent are here? | Suggest short distinct names and identify the current configuration. |
| Where should the two Workspaces live? | Suggest separate working directories for Management and this Machine's Operator, with names the user can change. |

For practical advice, consult the English index on the `guides` branch as needed. Setup can proceed without it.

If a known system is unreachable, restore access or inspect a backup before proceeding. Never infer a new installation from an empty mirror or a failed read. An archived or inactive index requires an explicit request to restore it. For an existing system go to **3**. For a partially completed setup, reconcile the existing entries and finish only the missing steps.

## 2. Start a new system

1. Check that the proposed locations are available and writable. Keep the repository separate from private state. Record the exact adopted source and revision. For an uncommitted tree, retain a reproducible snapshot of the adopted files and its hash. Never label uncommitted edits with a clean commit ID.
2. Create the private index. Write names, paths and Markdown as literal text so a shell cannot execute embedded content. Record how to read, refresh and write the index. For a local directory, reading and editing the original is sufficient. Give the Admin the path independently of any chat.
3. Register the current Machine and Agent. Create the two named working directories or adopt suitable existing projects. Record both Workspaces, their distinct locations and the current Agent as Owner of each. Make Management and the local Operator easy to identify.
4. Copy the five templates from [skills/](skills/) at the repository root into the private Skills location and retain the [license](LICENSE) with the copies. Record their location. Preserve any existing customizations. Bootstrap itself stays in The Seed.
5. Acting as the local Operator, establish local access, using a mirror only when useful. Apply the live `manage-agent` and `manage-workspace` guidance to connect the existing entries. Leave each Workspace with enough local guidance for another session to identify its duties and find the index. Record exactly what was added so it can be removed later.
6. If the application supports it, place this session in the Management project and verify the actual working directory. Otherwise give the user the path and a short resume instruction. Keep the original chat intact. Continue to **4**.

### Example of a minimal private index

This example uses a single local Machine. Substitute real locations and a verified revision. All names and the format are optional.

```text
Source   /projects/theseed at <exact revision>
Shared   /personal/shared/index.md, read and edit in place
Skills   /personal/shared/skills
Machine  laptop, local access, shared root /personal/shared, Operator ops
Agent    laptop/main, default assistant profile on laptop
Space    home, Management, /personal/home, Owner laptop/main
Space    ops, Machine Operator for laptop, /personal/ops, Owner laptop/main
Contact  open a session in the target directory with its Owner
Services none yet
```

## 3. Resume, repair or transfer

Read the existing index first. Locate the adopted specification, local entry points and live Skills. If a different copy of The Seed brought you here, switch to the recorded revision before making changes. Resolve conflicts with the Admin. Preserve the current source, unrelated entries and live Skills.

- **Same installation.** Reuse matching identities and working locations. Reopen Management and repair only missing connections. A healthy resume is read-only. An intentionally removed Skill stays removed.
- **Additional Machine or Agent.** Follow the live `manage-machine` or `manage-agent` Skill. Joining a Machine does not transfer Management.
- **Lost Management environment.** Reconstruct its duties, shared references and working location from the existing record. If the Owner or location must change, verify a replacement and update the same Workspace using the live `manage-workspace` Skill. Keep one Management entry. Reconnect surviving Machines when reachable. Report any lost local history.

If a necessary Skill is unavailable, use recoverable private copies or ask the Admin how to proceed. Do not silently restore defaults.

## 4. Check the result

From the local entry points, without relying on chat history, resolve the adopted specification, the current Agent, Management, this Machine's Operator and their Owners. Open a live Skill from shared data. If setup or repair changed the index, read back those changes from the authoritative copy. Otherwise leave it untouched and report which access you verified.

Return the paths, identities, changes, remaining manual steps and a way to resume. If an operation is unavailable, guide the user through just that step. Mark setup as partial until the required connections work. A wiki, communication service, additional Agent and second Machine can all wait.
