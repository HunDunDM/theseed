# The Seed Guides

Practical choices for people running The Seed.

English · [简体中文](translations/zh/README.md)

## Start here

[Where to keep Global Shared Data](global-shared-data.md) compares a local folder, a private GitHub repository and a NAS. It covers how to add a second Machine, handle conflicting edits and verify a migration.

## How to use these guides

The `guides` branch has its own history and follows no release schedule. Each guide describes the system it applies to. Check that scope against your adopted specification before using the advice. Updating this branch has no effect on your system.

For installation, select the **`main`** branch and start with its README. For an existing system, use the exact core revision recorded in your Global Shared Data. You can inspect that revision without changing branches. Replace `REVISION` with its commit ID.

```sh
git show REVISION:specification.md
```

## Contribute a practice

Start from `guides` and target `guides` in your pull request. Describe the decision, trade-offs and a way to check the outcome. Use fictional examples. Changes to the specification belong in a separate proposal on `main`.

[Agent instructions](AGENTS.md) · [MIT License](LICENSE)
