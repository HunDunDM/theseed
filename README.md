# The Seed

**Grow your own AI ecosystem.**

An open architecture for building a connected, evolving personal AI system.

English · [简体中文](translations/zh/README.md)

## Keep the projects you already use

Imagine a writing project on your laptop and a rendering workstation at home. You want illustrations for a chapter. Your writing assistant finds the illustration Workspace, sends its Owner a brief, and gets back a preview. The manuscript stays on the laptop. You can close the management session and keep working.

The Seed describes how to make that possible. It gives independent projects a shared way to find one another, identify who is responsible and change hands. You choose how to send the brief. A person can carry it between sessions until a direct connection is useful.

## Start with one machine

You need a copy of this repository and an AI assistant that can read and write local files, or guide you through those steps. A local folder is enough for shared data. There is no server to start.

Open the repository in the assistant, or give it the path. Send this in a session you want to keep for management.

> Initialize a new personal system using The Seed. Read AGENTS.md and follow the bootstrap guide. Check for an existing system first. Propose local paths and names. Preserve my existing projects, instructions and chats.

Accept the suggested names and paths in one reply, or ask the assistant to help you name your Machine, Agent, shared directory and two Workspaces.

This session becomes the first management session. The same Agent can own both Management and the local Machine Operator Workspace. The guide ends with a check that a fresh session can pick up the work.

**Returning on a new device?** Give the assistant the location of your existing Global Shared Data and ask it to resume that system. Keep the location and access method somewhere you can find even if you lose this machine.

## How it fits together

| Concept | Example |
| --- | --- |
| Machine | The laptop or workstation where work runs |
| Agent | A configured assistant on one Machine, independent of any one chat |
| Workspace | An ongoing project with its own work directory, knowledge and tools |
| Owner | The Agent responsible for a Workspace today |
| Global Shared Data | A private directory of Agents, Workspaces, services and shared Skills |

Management maintains the shared information. Each Machine Operator handles its own device. Workspaces can collaborate directly. Existing files, tools and local workflows stay useful if you disconnect.

## Read further

- [Agent instructions](AGENTS.md) explain which files to read for each task.
- [Specification](specification.md) defines the architecture.
- [Bootstrap](bootstrap.md) covers initialization and recovery.
- The templates cover [machines](skills/manage-machine/SKILL.md), [agents](skills/manage-agent/SKILL.md), [workspaces](skills/manage-workspace/SKILL.md), [upgrades](skills/upgrade/SKILL.md) and [uninstalling](skills/uninstall/SKILL.md).
- See the [`guides` branch](https://github.com/HunDunDM/theseed/tree/guides) for practical examples.

[MIT License](LICENSE) · The English specification is authoritative.

## Repository checks

[GitHub Actions](.github/workflows/test.yml) checks links, translation coverage, bootstrap sources and Skill metadata on pushes and pull requests. To run the same checks locally, use a Python 3.13 virtual environment at the repository root.

```sh
python -m pip install -r tests/requirements.txt
python -B -m unittest discover -s tests -v
```

The checks run without an AI model. They do not initialize a personal system.

## Naming & inspiration

The Seed takes its name from the virtual world creation package in *Sword Art Online*.

In my own system, I call The Seed **xseed**, the shared data **metax**, my personal wiki **wtree** (World Tree), and the Management Workspace **evo**.

These names are personal choices. Feel free to name your own world.
