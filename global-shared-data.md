# Where to keep Global Shared Data

The examples assume a readable index and a directory of shared Skills. Keep the layout you already use if it serves the same purpose.

## Choose by how the second Machine connects

| Situation | Starting point | Main trade-off |
| --- | --- | --- |
| One laptop and several Agents | Local directory | You arrange backups and any later sharing. |
| Two computers that are rarely online together | Separate private GitHub repository | You gain history and offline reads. Concurrent edits need reconciliation. |
| Machines already using a reliable home file server | NAS share | A common path simplifies updates. Losing the mount can interrupt access. |

Keep personal deployments separate from both public branches of The Seed. Share discovery information, service references and reusable Skills. Leave secrets, session transcripts and domain data in their appropriate stores. If a device cannot share certain information, omit it or keep a separate index within that boundary.

## Option 1 · Local directory

Here is one possible layout for a private directory outside the source checkout.

```text
personal/
├── shared/
│   ├── index.md
│   └── skills/
├── management/
└── ops/
```

Let each local Agent use the same index. Record the path somewhere you can reach without the original conversation. Include the directory in your backups. Try restoring a copy elsewhere and locating the adopted revision, both Owners and a live Skill from that copy.

## Option 2 · Private GitHub repository

Consider this when Machines need independent local copies and the data is suitable for that host.

1. Decide which files may leave the first Machine. Review names, paths, service addresses and the contents of Skills. Keep credentials local. If local Git history contains private material, start with a reviewed snapshot.
2. With the Admin's approval, use a separate private repository. Confirm its visibility and destination before the first push. Choose the authoritative branch. Keep its location and a recovery access method outside the repository.
3. Give each Machine one local checkout for its Agents. Record the remote, branch and refresh process. Keep device-specific authentication outside the shared files.
4. Read locally for routine work. Refresh after a failed lookup and before editing. Review the change, commit only the intended files, push and verify that a second checkout can see the update.

**Example conflict.** A laptop transfers a Workspace to a new Owner while the desktop edits its description. If the desktop push is rejected, fetch the current state and reconcile both changes. Keep the confirmed Owner and the new description. If both updates change ownership, resolve that choice before publishing. Avoid force-pushing over another Machine's changes.

## Option 3 · NAS share

Choose a shared directory and record each Machine's mount path. Check that two local paths actually refer to the same share. Coordinate writes when multiple Agents edit the same file.

If the mount disappears, verify the server and mount before writing. An empty local mount point can look like an unused directory. A recent local copy can support lookups while the server is down. Defer shared edits until the authoritative copy is available.

## Move without creating a second system

Pause shared edits, preserve the original and copy only the approved files. Keep the existing Machine, Agent and Workspace identities, the adopted core revision and the customized Skills. Record the new location and update local entry points.

From a fresh session on a second Machine, locate Management, the local Operator and the same live Skill. Verify an authorized change is visible from the first Machine. If verification fails, pause writes, reconcile any new changes and restore the previous access paths. Retire the old location only after the new one works.
