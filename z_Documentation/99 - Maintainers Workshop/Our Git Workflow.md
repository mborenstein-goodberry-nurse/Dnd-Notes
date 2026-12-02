# Our Git Workflow

**Category:** Maintainer's Workshop — original project procedure  
**Audience:** Maintainers of the original vault; optional example for other developers  
**Scope:** Git, SourceTree, PowerShell, worktrees, framework transfers, Production/Migration parity and release preparation  
**Verification:** Based on the original project's established branch roles, documented successful calendar and subclass transfers, prior parity checkpoints and supplied v2 vault snapshots. The snapshots do not contain Git history. Commands are examples for the identified repository arrangement, not a claim about the current branch tips or remote state.

> [!info] This is our arrangement, not a vault requirement
> The vault can be operated without Git, and another maintainer can choose a different version-control system or branching model. The general maintenance procedure is in [[z_Documentation/99 - Maintainers Workshop/Development and Customization|Development and Customization]]. This note records the original project's particular arrangement so that its maintainers can reproduce it, understand its boundaries and avoid accidentally transporting campaign information into the reusable framework.

*The Archivist recommends establishing which universe one is standing in before attempting to merge it with another.*

> [!abstract]- Table of Contents
> - [[#1. The branch model]]
> - [[#2. What may travel between branches]]
> - [[#3. Worktrees and working directories]]
> - [[#4. Before any commit or transfer]]
> - [[#5. Committing a framework change]]
> - [[#6. Targeted framework transfers with cherry-pick]]
> - [[#7. Worked example - automatic campaign calendars]]
> - [[#8. Existing-note changes and historical batches]]
> - [[#9. Production and Migration parity checkpoints]]
> - [[#10. Synchronizing between computers]]
> - [[#11. Protecting settings and campaign data]]
> - [[#12. Conflicts, unexpected changes and recovery]]
> - [[#13. Framework releases and future development]]
> - [[#14. Routine command reference]]
> - [[#15. Completion checklists]]

**Return:** [[z_Documentation/99 - Maintainers Workshop|Maintainers Workshop]] · [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**Companion references:** [[z_Documentation/99 - Maintainers Workshop/Framework Architecture|Framework Architecture]] · [[z_Documentation/99 - Maintainers Workshop/Development and Customization|Development and Customization]] · [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]] · [[z_Documentation/90 - Reference/Troubleshooting Reference|Troubleshooting Reference]]

## 1. The branch model

We maintain one repository with several intentionally different branches. The point is to separate reusable functionality, stable campaign data and ongoing historical reconstruction. They are not four copies that must always have identical contents.

| Branch (role name) | Purpose | Expected contents |
| --- | --- | --- |
| Master (`master` in earlier commands) | Clean, reusable release/template | Framework, shared rules library, distributable settings and completed handbook; no personal campaign or world history |
| `Developments` | Framework development and documentation | New features, tests, reusable library additions and handbook work; no working campaign history |
| `Production` | Stable working vault | Active and historical campaign records, world data, assets, campaign-specific plugin state and accepted framework |
| `SOD-Migration` | Temporary historical reconstruction workspace | Production-derived working vault plus reconstructed Sands of Desolation notes, sources/ledgers and accepted targeted framework improvements |

Use `git branch -a` and `git worktree list` to establish the exact spellings on the actual repository. Branch names can be case-sensitive; the role name Master is not an instruction to create a second branch called `Master`. Likewise a directory named `Development` can contain the branch `Developments`.

The Migration branch exists to bring a historical campaign into the current framework and progressively restore its records. It is not a second reusable template. Production continues to receive live-play notes while the reconstruction is in progress, including sessions that the historical reconstruction has not reached yet. Those notes must survive synchronization.

```mermaid
flowchart TD
    D[Developments: framework and handbook]
    M[Master: clean reusable release]
    P[Production: working campaigns]
    S[SOD-Migration: historical reconstruction]
    D -->|Reviewed reusable changes| M
    D -->|Targeted framework commits| P
    D -->|Targeted framework commits| S
    P -->|Periodic parity merge first| S
    S -->|Verified return merge| P
```

The arrows represent permitted transfer paths, not automatic synchronization or an instruction to merge every branch wholesale. A reusable fix discovered while working in Migration can be extracted and developed in Developments; the entire Migration history must not follow it.

## 2. What may travel between branches

Choose a destination according to the content of the change, not according to where it was first discovered.

| Change | Normal destination and transfer |
| --- | --- |
| Reusable template, script or CSS improvement | Developments first, then selected framework commit into Master and/or the working branches when approved |
| Campaign-specific dashboard query updated in existing note | Working branch; review whether Production needs the same change through normal parity |
| New general D&D reference | Developments if appropriate for the shared library; distribute as a separate reusable commit |
| New world NPC, actual Session Journal, character history, campaign illustration | Production or Migration as appropriate; never merge the campaign data into Master or Developments |
| Historical clarification, reconstruction ledger, batch patch | Migration; propagate to Production at reviewed parity checkpoints where appropriate |
| Incomplete handbook chapter | Developments until reviewed and ready to release |
| Local workspace, theme or device-specific preference | Usually local; review before committing or distributing |
| Calendar or manual map-marker data | Preserve working-vault state; never transfer wholesale as part of an unrelated framework fix |

> [!warning] Branch boundary
> Do not merge Production or SOD-Migration into Master or Developments. Do not merge Master and Production wholesale just because both should have the latest framework. Transfer the reviewed reusable changes instead. The branches have different purposes and potentially different ancestry.

For an isolated change, cherry-pick is our usual transfer. A broader framework integration may be appropriate if the complete incoming history and diff have been reviewed and contain only intended content. Do not assume a branch is clean simply because its name suggests that it is.

When a useful change was first made in a working campaign note, reimplement or extract the reusable part in the framework template, test it, and commit that separately. Then decide how to update already-created notes. The [[z_Documentation/99 - Maintainers Workshop/Development and Customization#10. Updating existing notes safely|existing-note migration guidance]] covers that distinction.

## 3. Worktrees and working directories

A Git worktree provides another working directory for a branch while sharing the repository's Git objects and references. The original project uses separate working vaults at home so that different branches can be opened in Obsidian without repeatedly switching a single folder between incompatible contents.

A representative arrangement is:

```text
Dnd Workspace/
    Development/       -> Developments
    Production/        -> Production
    SOD-Migration/     -> SOD-Migration
    (main or other working directory for master)
```

These names are illustrative; check the actual locations using the following read-only commands from any existing working copy:

```powershell
git worktree list
git branch --show-current
git rev-parse --show-toplevel
git branch -vv
```

A branch generally cannot be checked out simultaneously in two linked worktrees of the same repository. If a branch is already checked out, use its existing directory instead of switching to it elsewhere. Separate clones on other computers have their own local Git object stores and require remote synchronization.

### Opening a worktree in PowerShell, SourceTree and Obsidian

Use `Set-Location -LiteralPath` for paths with spaces or characters such as square brackets. For example, from a workspace parent directory:

```powershell
Set-Location -LiteralPath '.\SOD-Migration'
git rev-parse --show-toplevel
git branch --show-current
git status
```

Alternatively navigate to the actual full path in Explorer and open a terminal there. Do not infer the branch from the folder name or from a SourceTree tab's display title.

In SourceTree, add each existing working copy using its local folder rather than cloning it again. Check the checked-out branch and file status before staging or merging. Open the corresponding folder as its own vault in Obsidian. Git and Obsidian should point to the same working directory for the task.

### Adding a worktree when needed

Only do this when `git worktree list` confirms that the desired branch has no existing working directory. From the repository, for an existing local branch:

```powershell
git worktree add '..\SOD-Migration' SOD-Migration
```

For a new local branch from an already verified base, a command of the form `git worktree add -b NEW-BRANCH PATH BASE-BRANCH` creates the branch and checks it out in the specified directory. Replace the placeholders and confirm the base first. The original project already has its established branches; do not recreate them merely to follow this example.

Use Git's worktree commands to manage linked working directories. A linked worktree normally has a `.git` file pointing to repository administration data elsewhere; copying only that directory is not a reliable repository backup. Moving a linked worktree manually can break that connection. See Section 10 for storage considerations.

## 4. Before any commit or transfer

The most useful habit is to establish the source, destination and intended changed paths before running any write command.

```powershell
git rev-parse --show-toplevel
git branch --show-current
git status
git log -5 --oneline
git diff --stat
git diff --cached --stat
```

| Check | Reason |
| --- | --- |
| Working directory and branch | Prevents applying a correct command to the wrong vault |
| Source commit or branch | Confirms that the intended changes actually exist locally |
| Uncommitted changes | Protects in-progress reconstruction, manual edits and settings |
| Staged changes | Avoids committing unrelated files together |
| Existing operation | Detects an unfinished merge, cherry-pick or rebase before starting another |
| Remote tracking state | Establishes whether another computer has already published changes |
| Backup or recoverable commit | Protects against an unexpected result; untracked files need separate protection |

For a branch transfer, commit approved work and reach a clean tracked working tree before starting. A known unrelated untracked file such as `.obsidian/workspace.json` may be left alone if it cannot collide with incoming paths, but do not ignore unexplained untracked files. A commit or backup branch only protects committed data. Back up anything important that is untracked or ignored separately.

Close Obsidian when applying a broad patch, running an existing-note updater, moving working directories or performing a merge that touches notes/settings it might concurrently write. Reopen the intended vault after the operation and check the result.

## 5. Committing a framework change

Our normal framework change sequence is to work in Developments, validate the behavior, review the exact diff, and create a small commit that can be transferred independently.

1. Inspect the current templates and consumers of the proposed change; consult [[z_Documentation/99 - Maintainers Workshop/Framework Architecture|Framework Architecture]].
2. Modify the framework in Developments and test with disposable records. Do not mix generated test campaigns or calendars into the reusable commit.
3. Inspect the changed paths in SourceTree's File Status view. Select only files belonging to the coherent change and stage them. Inspect each diff, not merely its filename.
4. Review the staged diff and commit. Keep unfinished handbook changes, local settings and existing-note updates separate if they are not part of the intended transfer.
5. Validate the commit's contents before copying its SHA.

Example commands for the staged review:

```powershell
git diff --cached --name-status
git diff --cached
git commit -m 'Feature: Describe the specific framework improvement'
git show --stat HEAD
git show --name-status HEAD
```

Use `git --no-pager diff` or press `q` to exit Git's pager when reviewing a long diff. When staging from PowerShell, quote paths containing spaces and use `--` to end options. Avoid indiscriminate `git add .` in a mixed working vault.

A coherent change can include more than one file. The automatic calendar feature needed the campaign creation script, default calendar definition, Setup Quest and Session Journal templates. A commit containing only its script would not be a usable feature. Conversely, bundling every unfinished handbook chapter and current calendar state into that commit would make it inappropriate for targeted transfer.

Our class/subclass change similarly separated the reusable template update, existing-note conversion, and handbook edits. The existing-note updater was tested on copies first; the changes to working character notes were committed separately from the two framework templates.

## 6. Targeted framework transfers with cherry-pick

A cherry-pick applies the changes introduced by a selected commit to the current branch and normally creates a new commit with a different SHA. It does not integrate all of the source branch's history. This is why we use it to distribute individual fixes from Developments while keeping work-in-progress features and handbook drafts there.

```mermaid
flowchart TD
    A[Validated framework commit in Developments] --> B[Inspect exact changed paths]
    B --> C{Only intended reusable changes?}
    C -->|No| D[Separate or correct the commit]
    D --> B
    C -->|Yes| E[Open destination worktree]
    E --> F[Check branch, status and source SHA]
    F --> G[Cherry-pick selected commit]
    G --> H{Conflict or unexpected result?}
    H -->|Yes| I[Inspect and resolve or abort safely]
    H -->|No| J[Review new commit and live-test]
    J --> K[Push reviewed destination branch]
```

### SourceTree and PowerShell procedure

On the source branch, locate the reviewed commit in SourceTree's history and copy its SHA (the context menu may be labelled Copy SHA to Clipboard). In the destination worktree, first run:

```powershell
git branch --show-current
git status
git show --stat SOURCE_SHA
git show --name-status SOURCE_SHA
```

Replace `SOURCE_SHA` with the actual SHA, without quotation brackets or angle brackets. If the destination does not know the source commit, fetch it from the remote after the source has been pushed. Within linked local worktrees of the same repository, no push/fetch is required just to make the commit available.

When the branch, file list and source commit are correct:

```powershell
git cherry-pick SOURCE_SHA
git status
git log -1 --oneline
git show --name-status HEAD
```

Optionally use `git cherry-pick -x SOURCE_SHA` to record the source commit in the new commit message. This is a useful future traceability enhancement, not something all of our historical commits already use.

If several commits depend on one another, inspect and transfer them in their intended order, or create a separately reviewed coherent patch. Do not blindly pick a range. A commit may apply without conflicts but still depend on functionality absent from the destination. Compare the actual feature behavior afterward.

If Git reports an empty cherry-pick, the change may already be present through another transfer or parity merge. Check the source diff and destination implementation before deciding to skip. `git cherry-pick --skip` is for an operation in progress, not a way of ignoring an unexplained discrepancy. For conflicts see Section 12.

## 7. Worked example - automatic campaign calendars

This is a documented successful v2 transfer, not a command to repeat today. We tested automatic Calendarium creation in Developments and Migration and confirmed that a new Session Journal could be created using the generated calendar. The implementation and compatibility details are in [[z_Documentation/99 - Maintainers Workshop/Automatic Campaign Calendars - Development Notes|Automatic Campaign Calendars - Development Notes]].

The framework commit contained exactly four paths:

```text
z_Scripts/prepareNewCampaign.js
z_Templates/1. Story World Templates/Events/Setup Quest.md
z_Templates/1. Story World Templates/Notes/Session Journal.md
z_System/Default Campaign Calendar.json
```

The commit message was `Feature: Automatic campaign calendars and setup improvements`. We deliberately excluded `.obsidian/plugins/calendarium/data.json`, `.obsidian/appearance.json`, the generated test records and the incomplete handbook. Handbook edits and the Campaign Index's handbook link were committed separately.

The targeted cherry-pick into SOD-Migration succeeded, producing commit `266ecb2` at that historical checkpoint. Four files changed, and the default calendar JSON was created. These details record what happened then; they are not evidence that a particular branch currently points to that commit.

In the destination vault, a disposable campaign demonstrated that calendar generation worked independently of the source worktree's calendar state. Session creation also succeeded. Test cleanup needed to remove only the disposable campaign/world and its calendar, preserving the existing campaign calendars. That is the central lesson: transfer the mechanism that creates a calendar, not another vault's existing calendars.

## 8. Existing-note changes and historical batches

A template update changes future notes; it does not automatically update the previously generated notes in Production or Migration. The same is true for embedded Dataview queries. Decide whether a data migration is necessary after the framework change is accepted.

For a targeted existing-note updater, use our established sequence:

- Commit the existing approved baseline; back up important uncommitted or untracked material.
- Confirm the intended working vault and close it in Obsidian.
- Run the updater in preview/dry-run mode. Review its eligible records, exceptions and proposed changes.
- Apply only after scope approval. Inspect the Git diff and run a repeat preview if supported.
- Verify representative live displays, preserve manual edits, and commit the existing-note changes separately.

For historical reconstruction, the authoritative processing workflow is [[z_Documentation/16 - Historical Reconstruction|Historical Reconstruction]] and the relevant handoff instructions in [[z_Documentation/17 - The AI Collaboration Guide|The AI Collaboration Guide]]. A batch may contain journal work, worldbuilding, source/ledger updates and closeout checks. Import only the reviewed patch into the actual current Migration baseline, not an older full copy of the vault.

Before committing an approved batch, check changed paths, correct chronology, YAML, links, reciprocal relationships where appropriate and the reconciliation of new world records with the journals. Preserve original sources and later real session records. Do not apply future historical facts globally merely because the vault contains them.

Keep the purpose of commits clear. Journal updates, worldbuilding, corrections and closeout can be separate commits when that makes review and recovery easier. A coherent approved batch can also be committed together when appropriate. Git commit dates are not the in-game or historical session dates; those belong in the records and evidence ledgers.

If a useful shared rules reference or framework improvement emerges during a batch, split that reusable work from the campaign patch. Developments receives the shared material; Migration receives the campaign-specific supplement. This avoids carrying historical data into the clean framework branches.

## 9. Production and Migration parity checkpoints

Unlike the framework branches, Production and SOD-Migration share campaign history. We periodically bring them into parity so Production benefits from the reviewed reconstruction and Migration receives newly recorded live-play information.

This is an intentional two-way integration between **these two branches only**. We do not perform it automatically after every batch; choose a sensible reviewed milestone. Do not treat the presence of a new Production journal as permission to process it out of historical order in Migration.

```mermaid
flowchart TD
    P[Production: reviewed committed work]
    S[SOD-Migration: reviewed committed reconstruction]
    P --> A[Merge Production into SOD-Migration]
    S --> A
    A --> B[Inspect conflicts and review combined vault]
    B --> C{Both histories and new records preserved?}
    C -->|No| D[Resolve or stop for review]
    D --> B
    C -->|Yes| E[Commit any reviewed merge corrections in Migration]
    E --> F[Fast-forward Production to SOD-Migration]
    F --> G[Confirm branch tips and test working vaults]
    G --> H[Push both reviewed branches]
```

### Prepare the checkpoint

1. Finish and review the intended batch or milestone. Commit approved Migration work and commit any outstanding approved Production changes separately.
2. Synchronize any relevant remote changes from other computers before starting. Ensure that both local branches represent the intended latest baselines.
3. Check `git status` in both working directories. Do not proceed with a partially applied patch or pending operation. Back up any important untracked files.
4. Note the current tip SHA of each branch with `git rev-parse Production` and `git rev-parse SOD-Migration`. A local safety branch or tag pointing at either tip can provide a recovery reference. It does not capture working-tree changes.

To preview the histories and the differences between the tips, use these read-only commands from either worktree:

```powershell
git log --left-right --oneline Production...SOD-Migration
git diff --name-status Production SOD-Migration
git diff --stat Production SOD-Migration
```

The two-dot style comparison of tips (or the two separate revision arguments shown here) describes how their files differ at that moment. It is not a prediction of the exact result of a three-way merge. The three-dot log shows commits reachable from either branch but not both. Review relevant file diffs, not just the summary counts.

### Step 1 - merge Production into Migration

Open the **SOD-Migration worktree** in PowerShell or select it in SourceTree. Check the current branch before starting:

```powershell
git branch --show-current
git status
git merge Production
```

This makes Migration the integration and review environment. If there are conflicts, inspect them there. In particular, preserve completed historical work, new live journals, user edits and campaign plugin state from both sides. Do not resolve every conflict by choosing one branch's version of every file. The correct result may combine changes from both branches.

If necessary, complete the merge with the reviewed resolutions and commit any additional corrections in Migration. Verify the combined vault in Obsidian before updating Production. This step is where we catch content or rendering problems rather than making the stable working vault the experiment.

### Step 2 - return the reviewed result to Production

Open the **Production worktree**. Ensure it is still at the expected tip, no one has added intervening work, and it has a clean tracked working tree.

```powershell
git branch --show-current
git status
git merge --ff-only SOD-Migration
```

Because Migration now includes the previous Production tip, the return can normally be a fast-forward. `--ff-only` deliberately refuses a new divergent merge. If it fails, stop and determine whether Production advanced after the checkpoint or whether the first merge was incomplete. Do not drop the flag simply to make the command succeed. Review the new Production commits and repeat the integration in Migration if appropriate.

In SourceTree, the equivalent first operation is merging the local Production branch into the checked-out Migration branch. For the return, use PowerShell if the GUI does not clearly offer a fast-forward-only operation.

### Step 3 - verify parity and publish

After the successful return:

```powershell
git rev-parse Production
git rev-parse SOD-Migration
git diff --exit-code Production SOD-Migration
```

At this particular checkpoint, matching tip hashes establish that the branches refer to the same committed history. An empty diff establishes that their committed file trees agree, which can also be true when commit histories differ. Neither proves that untracked files, local workspace settings or live application state are identical.

Check that Production still contains its newer real session records and that reconstructed notes and approved worldbuilding are present. In both working vaults, check important calendars and representative dashboards. Push both branches only after reviewing the result. If one push is rejected, fetch and investigate; do not force it merely to make the two branches match.

At future sessions the branches may diverge again; that is expected. Master and Developments are not participants in this parity operation.

## 10. Synchronizing between computers

The original project uses SourceTree and PowerShell on multiple computers. The home worktrees share one local repository, but other machines have separate local repositories. An update does not appear on another computer merely because it has been committed locally.

```mermaid
flowchart LR
    A[Home working vault] -->|Commit and push| R[Git remote]
    R -->|Fetch and integrate| B[Other computer working vault]
```

### Publish a reviewed commit

From the intended branch, inspect status and history first. With the correct upstream already configured, the usual command is:

```powershell
git push
```

For example, to explicitly publish the Migration branch to its expected remote branch:

```powershell
git push origin SOD-Migration
```

If there is no upstream, inspect `git branch -vv` and `git remote -v`. Set the upstream only after confirming the intended remote and branch. Do not include remote URLs containing credentials in shared screenshots or documentation.

### Receive changes on another computer

Open the correct working vault there. Preserve local changes first, then:

```powershell
git branch --show-current
git status
git fetch origin
git branch -vv
git status -sb
```

For an ordinary receiving worktree whose checked-out branch is simply behind its verified upstream, use:

```powershell
git pull --ff-only
```

Fetching updates remote-tracking references; it does not itself update the working files. A fast-forward pull integrates the upstream only if no divergent merge is needed. If the local branch is ahead or diverged, compare histories and decide how to integrate the work; do not assume the remote is authoritative over unpublished local work. SourceTree's Fetch and Pull operations provide the same underlying Git operations, but confirm the destination branch and integration mode.

Local linked worktrees do not need this remote round trip for a cherry-pick from one to another. They do need the remote when transmitting the work to a different repository on another computer.

### Storage and file synchronization

We have previously encountered interference from OneDrive while working with Git repositories. Git's index, lock files and worktree administration are not ordinary documents to be synchronized concurrently by a general-purpose file sync tool. A safer working arrangement is to keep Git working repositories in ordinary local folders outside active file synchronization, using the remote for Git transport and a separate, deliberate backup strategy for files not tracked by Git.

Moving a whole standalone clone (including its actual `.git` directory) with Git, SourceTree, Obsidian and sync activity stopped is different from moving only a linked worktree. For a linked worktree, first inspect `git worktree list`. Git supports `git worktree move OLD_PATH NEW_PATH` for eligible linked worktrees; the main worktree and some special configurations cannot be moved this way. If the main repository or linked worktrees have already been relocated, `git worktree repair` may be appropriate after confirming the new paths and backing up the repository. Do not delete or recreate Git administration files blindly.

After an approved relocation, verify `git worktree list`, `git status`, `git branch -vv` and `git remote -v` before receiving or publishing changes. Update the working-copy paths in SourceTree and open the relocated vault in Obsidian. Check that the application is no longer writing to the old directory. Exact local paths vary between computers and are deliberately not hardcoded into this note.

## 11. Protecting settings and campaign data

Framework files are not always confined to `z_Scripts` or `z_Templates`. Some framework functionality lives in `.obsidian` plugin settings, CSS snippets, QuickAdd configuration and the root-facing dashboards. Conversely, some plugin settings store actual campaign data. File location alone is not sufficient to decide whether a change is safe to distribute.

| Path or category | Review considerations |
| --- | --- |
| `z_Templates`, `z_Scripts`, reusable `z_System` files | Often reusable framework, but verify the actual changed content |
| `Campaigns/Campaign Index.md` | Can contain reusable navigation changes; do not assume all of `Campaigns` is framework |
| Other `Campaigns`, `Worlds` and campaign-specific assets | Working records and history; preserve branch boundaries |
| Shared rules library and DM Screen | Reusable references; separate from individual character or encounter records |
| `Reconstruction` | Historical source/ledger material; not part of the clean template |
| `.obsidian/plugins/calendarium/data.json` | Existing calendars, current dates and events; protect from unrelated transfers |
| Leaflet plugin data | Manually placed markers may be present; preserve them when changing map templates |
| QuickAdd and Templater settings | May contain essential macro IDs, paths and configuration; review specific changes rather than excluding all plugin settings |
| `.obsidian/snippets` and theme settings | Shared styling may be intentional; distinguish it from personal appearance changes |
| `.obsidian/workspace.json` and other workspace-state files | Often local navigation/layout state; do not stage just because Git lists them |

The [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]] identifies plugin-owned state and dependencies in more detail. Keep secrets, private recordings, unnecessary exports and personal information out of shared commits. A `.gitignore` entry prevents new untracked files from being added accidentally; it does not untrack a file already in history. Review ignore policies before changing them, and do not blanket-ignore `.obsidian` because some of its configuration is part of the framework.

### Line endings and large apparent diffs

The original project has seen snapshots where many shared files differ only in line endings. On Windows this can produce a large-looking comparison without a corresponding change in the note content. Review representative diffs with `git diff --ignore-space-at-eol` as a diagnostic aid and check relevant Git attributes/settings. This option also hides other end-of-line whitespace changes, so it is not proof of byte-for-byte equivalence or permission to ignore every reported difference. Keep any repository-wide line-ending normalization separate from content changes, and do not modify global Git settings casually.

## 12. Conflicts, unexpected changes and recovery

A conflict is a request for a decision, not an instruction to discard one side. Stop and read `git status` first. Determine whether a merge, cherry-pick or other operation is actually in progress. Close Obsidian and preserve important working files before performing recovery steps.

| Situation | First response |
| --- | --- |
| Wrong branch or unexpected directory | Stop; inspect current branch, worktrees and working files before switching |
| Uncommitted changes block a transfer | Review and preserve them in their proper branch; do not discard them merely to obtain a clean status |
| Cherry-pick reports conflicts | Inspect the source commit and conflicting paths, preserve target campaign data and decide whether to resolve or abort |
| Parity merge reports conflicts | Review both branches' changes; retain both sets of valid campaign records |
| Fast-forward-only merge or pull refuses | Fetch if appropriate and examine divergence; do not override the safeguard without review |
| Push rejected | Inspect the remote and local history; integrate deliberately rather than force-pushing |
| Lock or sync-related error | Stop competing Git/Obsidian/sync processes; identify the lock and repository state before touching administration files |
| Unexpected changes after a successful operation | Inspect the commit and working-tree diff; preserve a recovery copy before choosing a remedy |

For an ordinary conflict in an ongoing merge or cherry-pick:

```powershell
git status
git diff --name-only --diff-filter=U
git diff
```

Use the actual Markdown, YAML or JSON content to decide the correct resolution, not just the conflict labels. In particular, `ours` and `theirs` are relative to the current operation. On a cherry-pick into Migration, the incoming change may be a framework template, but a manually customized working record must still be protected. Inspect the surrounding context and any plugin-state differences. Mark only resolved files as staged (using SourceTree or `git add --` with specific quoted paths), then inspect the staged diff.

For a cherry-pick in progress, continue with `git cherry-pick --continue` once the resolutions have been reviewed. For a merge in progress, use `git merge --continue` (or the corresponding merge commit in SourceTree). The appropriate command depends on the actual operation shown by `git status`.

If proceeding would be unsafe, and the operation is still in progress, the corresponding `git cherry-pick --abort` or `git merge --abort` can abandon it. These are not generic undo commands. Review and back up valuable local changes, especially changes made after the operation began, before aborting. Do not run both commands speculatively or assume a successful commit can be undone by aborting it.

For a completed, shared commit that needs undoing, a reviewed `git revert` of an ordinary commit can preserve history while creating an inverse change. Reverting a merge has additional mainline and future-integration implications and requires separate review. For unpublished work, other recovery approaches may be appropriate, but do not use `git reset --hard`, `git clean`, forced branch updates or force-push as routine troubleshooting. These can discard data or disrupt shared history. Inspect and preserve the current state first; a reflog is useful for locating earlier commits but is not a backup of uncommitted files.

If asking for assistance, provide the command, exact error, `git status`, current branch, intended target and relevant file list. Redact private paths or remote credentials if necessary. See the [[z_Documentation/90 - Reference/Troubleshooting Reference|Troubleshooting Reference]] for application-level checks after the Git operation.

## 13. Framework releases and future development

The purpose of Master is to remain a clean, reusable release. Developments contains the changes being prepared for a release. Production and Migration need stable functionality without losing their own campaign histories.

The following is our intended release procedure for the completed v2 handbook and later framework updates, rather than evidence that the final release has already taken place:

1. Finalize the intended reusable change set in Developments. Complete the relevant regression tests, documentation updates and release notes. Keep disposable campaign records and calendar state out of the commit.
2. Inspect the proposed release contents and the ancestry of the intended destination. Confirm the current Master branch spelling, tip, remote and working directory. Use isolated cherry-picks where appropriate; integrate a larger clean framework branch only after reviewing its entire incoming history and content.
3. Review the Master result as a reusable vault, including the Campaign Index, handbook, templates, scripts, required settings and shared rules resources. No personal campaign/world records, private reconstruction sources or test calendar should enter it.
4. Test a fresh copy or disposable worktree of the release. A change that works only in the maintainer's existing working vault is not necessarily ready for distribution. Record the actual verification and any known limitations.
5. Bring reviewed reusable updates into the relevant working branches. Handle necessary changes to existing campaign notes separately and in scope. Validate campaign data and plugin state in each destination before publishing it.
6. Publish the reviewed commits. If using release tags, select a clear version label and tag the verified release commit, not an arbitrary current tip. Verify the chosen label and commit before pushing the tag. Tags are an optional release improvement; this note does not assert that a particular version tag exists today.

The final v2 handbook should describe the framework actually shipped with it. When v3 development begins, keep the accepted v2 baseline and stable Production usable while the redesign is tested in Developments. Do not propagate incomplete experiments into working campaigns just because they are visually appealing.

The eventual SOD-Migration closeout will be a separately reviewed milestone: confirm that reconstruction is current, preserve evidence and working records, perform the final parity check, and decide whether the temporary branch/worktree is still needed. Do not delete the branch or remove its worktree before the accepted content is recoverable and the working vault is confirmed. This note does not claim that the reconstruction is complete or prescribe a future theorizing workflow.

## 14. Routine command reference

Use these commands in the actual working directory, replacing uppercase placeholders with the intended values. Confirm the branch spelling and remote before running any write operation. A read-only command is normally safe to use for diagnosis; the other commands below require the relevant review described in earlier sections.

| Purpose | Command |
| --- | --- |
| Locate this working directory | `git rev-parse --show-toplevel` |
| Identify the checked-out branch | `git branch --show-current` |
| List local/remote branches | `git branch -a` |
| Inspect worktrees | `git worktree list` |
| Check tracking and status | `git branch -vv` · `git status -sb` |
| Inspect local changes | `git diff --stat` · `git diff` |
| Inspect staged changes | `git diff --cached --name-status` · `git diff --cached` |
| Inspect a commit | `git show --name-status SHA` · `git show SHA` |
| Inspect branch divergence | `git log --left-right --oneline BRANCH_A...BRANCH_B` |
| Compare committed trees | `git diff --name-status BRANCH_A BRANCH_B` |
| Fetch remote references | `git fetch origin` |
| Receive a non-divergent upstream update | `git pull --ff-only` |
| Transfer a selected reviewed commit | `git cherry-pick SHA` |
| Integrate Production in Migration | `git merge Production` (in Migration only) |
| Return reviewed Migration to Production | `git merge --ff-only SOD-Migration` (in Production only) |
| Publish reviewed current branch | `git push` (with verified upstream) |
| Inspect unresolved conflicts | `git diff --name-only --diff-filter=U` |
| Continue an operation | `git cherry-pick --continue` or `git merge --continue`, as appropriate |
| Abandon an in-progress operation | `git cherry-pick --abort` or `git merge --abort`, after review |

If using a single working directory rather than linked worktrees, `git switch BRANCH` selects a local branch after the current work has been preserved. In a linked worktree setup use the existing worktree for that branch instead. The PowerShell and SourceTree procedures in this note are alternative ways of operating on the same Git repository, not two independent sets of changes that must both be executed.

## 15. Completion checklists

> [!check]- Framework feature transfer
> - [ ] Source and destination branches verified.
> - [ ] Reusable commit inspected; no unrelated campaign/plugin state or incomplete handbook changes.
> - [ ] Destination baseline and important local files protected.
> - [ ] Cherry-pick completed without unresolved conflicts.
> - [ ] Resulting diff and required dependencies reviewed.
> - [ ] Representative live test passed; existing campaign data remains intact.
> - [ ] Documentation and any necessary existing-note migration handled in their intended scope.
> - [ ] Reviewed commits published to the intended remote branches when ready.

> [!check]- Production and Migration parity checkpoint
> - [ ] Both working branches synchronized with intended upstreams; approved local changes committed.
> - [ ] Original tip SHAs recorded and recoverable.
> - [ ] Production merged into Migration first.
> - [ ] Conflicts and combined content reviewed; newer live journals and reconstructed history preserved.
> - [ ] Combined Migration vault checked before updating Production.
> - [ ] Production fast-forwarded to the reviewed Migration result.
> - [ ] Tip hashes and committed tree checked; no unresolved operations.
> - [ ] Important calendars, maps and representative dashboards checked.
> - [ ] Both reviewed branches pushed when ready; framework-only branches untouched.

> [!check]- Receiving changes on another computer
> - [ ] Correct local working directory, branch and upstream confirmed.
> - [ ] Local work and untracked data protected.
> - [ ] Remote fetched; incoming changes reviewed.
> - [ ] Fast-forward update completed, or divergence handled through deliberate review.
> - [ ] Obsidian opens the correct working vault; representative changes visible.

> [!check]- Reusable framework release
> - [ ] All intended components and their documentation reviewed as one release.
> - [ ] Reusable contents separated from private campaign data, local state and test records.
> - [ ] Master integration reviewed, not an indiscriminate working-vault merge.
> - [ ] Fresh-vault and regression checks completed or limitations explicitly recorded.
> - [ ] Working branches updated in scope; existing-note migrations reviewed separately.
> - [ ] Release commit and any chosen tag verified and published.

The enduring rule is that **a successful Git operation is not by itself a successful vault update**. Git can show that a change was applied; the maintainer still needs to confirm that the content and its behavior are correct.

Return to [[z_Documentation/99 - Maintainers Workshop|Maintainers Workshop]] or [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]].

[[#Our Git Workflow|Back to top]]
