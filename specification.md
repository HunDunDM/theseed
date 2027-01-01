# The Seed specification

## Principles

1. **Independence.** An Agent or Workspace may predate the system and outlive it. Local work can continue while Management or shared data is unavailable, subject to the project's actual dependencies.
2. **Minimal integration.** Keep existing projects, instructions, tools, accounts and sessions intact. Add only what the connection needs.
3. **Reversibility.** Make each addition identifiable and removable. Record dependencies introduced later so they can be replaced before disconnecting.
4. **Peer collaboration.** Workspaces may contact each other directly. Management and Machine Operators are peers with maintenance duties. No central scheduler or always-on management session is required.
5. **Portability.** Each Workspace decides what to keep long term and how to preserve it. The Admin must be able to access, move and reuse that material across Agents and platforms. Prefer open formats and interoperable protocols where practical.

## Identity and responsibility

| Term | Meaning |
| --- | --- |
| Admin | The person who controls the system, chooses its rules and authorizes actions. |
| Machine | A device or environment that hosts Agents and has its own local setup. |
| Agent | One configured installation or profile on one Machine. Distinct homes can identify separate Agents using the same program. Changing account, model version or session need not change identity. |
| Workspace | An enduring scope of work with a distinct primary working location, responsibilities and resources. It can expand to multiple projects, databases and services. |
| Owner | The one Agent responsible for a registered Workspace at a time. An Agent may own many Workspaces. Other Agents may assist. |
| Session | An interaction with an Agent. A Workspace may span many sessions and exist with none open. Ordinary sessions can remain outside the system. |

Keep Agents and Workspaces as separate lists. Give each entry an unambiguous reference. Changing an Owner, moving a directory or renaming a project preserves the Workspace's identity. Retain the last assignment during outages. Replace it explicitly when transferring responsibility.

## Maintenance

**Management** is one Workspace per system. It maintains the shared directory of resources, registers Machines, establishes their Operators, coordinates recovery and performs explicit upgrades. It can be reconstructed from the adopted specification, Global Shared Data and access to them. No dedicated process, account or Agent is required.

**Machine Operator** is one Workspace per registered Machine. Its Owner runs on that Machine. It maintains local access to the specification and shared data, installs or connects Agents as authorized, and keeps local entries current. One Agent can own both maintenance Workspaces.

Routine monitoring, personal knowledge management and experiments can live in ordinary Workspaces. The Admin decides how to evolve or combine them. Each Workspace handles its own external inputs, interfaces and access controls. The Seed adds no internal permission hierarchy. A peer request cannot expand the user's authorization.

## Global Shared Data

Keep a private, discoverable record outside the public project. Any readable layout works, including a single index and a folder of Skills. A fresh Agent must be able to find:

- the source and exact adopted revision of The Seed, such as a Git commit or a content hash with a retrievable snapshot
- Machines, how to reach them, their Operators and local access paths
- Agents, their host Machines and enough information to distinguish configurations
- Workspaces, their locations, Owners and ways to contact them, including which Workspace handles Management
- shared services, where to find the live Skills, and how to refresh and publish changes

Record access instructions or credential references rather than secret values. Keep domain data and session histories with their Workspaces. A personal wiki, if present, needs only a service entry. Keep a way to locate the shared data independently of the index itself.

Each Operator provides a local access point. A direct path, mount or mirror can serve multiple Agents. Ordinary reads may use a recent local copy. Refresh after a failed lookup and before shared edits. Resolve conflicting changes before publishing. If the authoritative copy is unreachable, defer writes and decisions that require current ownership or access information.

## Daily work and collaboration

Prefer a short local Workspace instruction, such as an addition to an existing project guide. Identify the Workspace and where to look for shared resources. Global hints are optional. An existing project can be connected in place. Its own organization and language remain its choice.

- **Within one Workspace**, keep the working context together. Assistants can work in parallel or review each other. The Owner integrates results. No shared task record is required.
- **Across Workspaces**, send a separate request to the receiving Owner with the goal, necessary context and a return route. A new request begins work in the receiving Workspace. A follow-up can resume that work using a reference the receiver recognizes. Only keep the mapping to local sessions and status for as long as useful.

For example, a writing Workspace may request an illustration. The illustration Owner chooses how to render it and returns the preview. Neither side needs the other's entire session. An available local or remote service may wake the receiver. Otherwise queue the request or let the user carry it. No specific transport is required.

## Change and exit

Bootstrap copies English Skill templates into Global Shared Data once. Thereafter the system uses its own Skills. An Owner can improve local practices independently. Management changes the adopted revision only through an explicit upgrade and reviews template changes separately.

Before moving work, verify the destination can resume it. Update the shared record and check discovery before retiring the source. Disconnecting removes integration changes while preserving the user's projects. A full uninstall accounts for every Machine and leaves final removal of the active management environment to the Admin.
