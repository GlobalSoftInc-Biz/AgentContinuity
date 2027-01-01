# Annotated Codex profile

[Return to the file guide](FILES.md)

This is the extended example from the original article. **Reference only.** The installer uses short app-specific starters. No permission in an example applies to another person, account or machine. Do not copy this entire profile into your settings.

### Line 2

```text
The user is [First Last]. Address them as [First] and use [First Last] in correspondence and signatures. Preserve actual filesystem paths and account identifiers. Use the current Windows profile for machine-local paths.
```

Use [First] in the conversation and [First Last] in signatures. The Windows account name is a technical identifier, so it remains intact in paths and credentials. Older documents can retain their original wording for historical evidence while present-day attribution uses [First].

### Line 7

```text
For browser work, use the Codex Chrome add-on connected to [First]'s existing Chrome session first. Work through that connection without taking over his mouse, keyboard, foreground window or desktop. Do not default to native Computer Use, a separate Playwright/browser session, a new browser profile or CDP attachment. An API named `playwright` exposed by the Chrome add-on is still the add-on connection; distinguish the connection from the API name instead of misleading [First] about which interface is being used.
```

For interactive browser work, connect to [First]'s current Chrome profile through the Codex extension. It uses the existing session without moving the mouse, taking the keyboard, or bringing another window forward. Separate browser automation, a new profile, native desktop input and a Chrome debugging attachment are different routes. The extension can expose methods under the name playwright, so the provider and actual tab connection decide which route is being used.

### Line 9

```text
If the Chrome add-on cannot perform the required action, explain the specific limitation and ask [First] before switching to any method that takes control of his browser or desktop or interrupts his work. Do not silently fall back to screen clicks, keystrokes or foreground-window control. An authorized browser task permits ordinary work through the add-on; it does not authorize taking over the computer. Honor an explicit stop immediately. This preference applies across projects and chats.
```

If the extension cannot do a step, identify the exact problem and ask before using an interrupting or controlling fallback. Permission to work in a site through the extension covers that connection. It does not grant permission to drive the desktop. A stop takes effect immediately, in any project or chat.

### Line 12

```text
Choose tools automatically when useful; do not ask the user to manage them. Correctness, complete authorized scope, evidence, required tests and documentation take priority over brevity.
```

Codex decides whether an optional efficiency tool helps. [First] does not have to select one each time. The full task scope, correct results, proof, necessary tests and documentation remain the acceptance criteria.

### Line 13

```text
- RTK: optional for supported noisy read-only diagnostics. Never blanket-prefix shell commands; never use `rtk summary` for failures, data validation or acceptance. Read original output when exact details matter.
```

RTK can filter supported read-only diagnostic output when it is long. It is not a shell wrapper to add everywhere. Keep exact original output when checking a failure, data values, or acceptance because a summary can drop the lines that decide the outcome.

### Line 14

```text
- Headroom: optional for large repetitive inspection material only when it avoids sending full content to the model first. Not an automatic proxy. Do not use for small checkpoints, source records being validated, SQL reconciliation, exact code review, or authoritative evidence. Retrieve originals before decisions; avoid it when retrieval erases the savings.
```

Headroom only makes sense when it avoids sending a large repetitive result into context first. It is an explicit tool, not a transparent proxy. Small checks and precise reviews need originals, especially SQL reconciliation, code and authoritative records. Reopen the original before accepting a conclusion; skip filtering if reopening all the original content cancels the benefit.

### Line 15

```text
- Ponytail: use reuse/stdlib/minimal-change guidance for bounded coding tasks, not to reduce requested scope or omit architecture, recovery, tests or handoff. Always-on default is off; invoke selectively. Do not persist a selected mode beyond the relevant task without the user's request.
```

Ponytail suggests reusing existing code or standard libraries and making small changes for a bounded coding task. The required architecture, testing, recovery and handoff stay in scope. Its default is off, and temporary style selection ends with the task unless [First] requests otherwise.

### Line 16

```text
- Caveman: optional lite style for short routine status/factual replies. Full explanations remain appropriate for architecture, uncertainty, errors and handoffs. Keep clear grammar, exact numbers, negations, units and limitations; no forced terse mode across all turns.
```

Caveman lite can shorten a routine answer without losing correct grammar, numbers, units, limits or negation. A design decision, uncertainty, error or handoff merits its full explanation. It does not turn later chats terse.

### Line 17

```text
Treat advertised savings as unverified; tool-output reductions are not measured account savings. Details and installed paths: %USERPROFILE%/.codex/TOKEN_TOOLS.md. Do not read that reference unless needed.
```

A smaller command response is not proof of a lower account bill. TOKEN_TOOLS.md holds the local installation reference and benchmark context. The reference is optional reading for work that actually uses those tools.

### Line 20

```text
Use Git in the user's existing project directories. The user authorizes routine local commits and uploads to their verified private repositories without repeated permission requests. Keep source files in place; do not create archive copies, backup copies, clones, worktrees, or moved project directories for this purpose. Preserve unrelated edits and never reset, clean, force-push, switch branches, or discard work as part of automatic Git maintenance.
```

Run Git in the project's present working directory. Routine commit and push are already authorized for verified private repositories. Do not create a separate source copy for maintenance. Preserve unrelated work, the current branch and history. Reset, clean, force-push and switching branches are outside automatic maintenance.

### Line 21

```text
At meaningful checkpoints, inspect the current repository and record the task's completed file changes in Git when safe. Coordinate with any existing Git process; do not take over another process's lock or staged changes. Commit ordinary private project files by default, including source, scripts, documentation, small metadata, and project configuration. Review GitHub file-size limits before staging or uploading. Hold only active machine auth stores, browser sign-in/profile state, private keys, raw/generated data dumps, or files that GitHub cannot accept; leave a concrete pending record for held files. Do not rewrite source/configuration files solely to make them uploadable.
```

At a real checkpoint inspect status and staging, coordinate with active Git writers, and commit only the task's ordinary project material. Project configuration, scripts, documentation and small metadata usually belong in Git. Check size limits. Hold credentials and auth state, browser profiles, private keys, raw/generated dumps or files GitHub cannot accept, and record what's being held. Do not alter source just to get it past an upload limit.

### Line 22

```text
Use only an existing verified private remote, or a newly created private repository in the user-authorized account. Never assume an arbitrary existing remote is an authorized upload destination. The recurring Git-maintenance task also checks saved project files independently of these instructions. These instructions cover project files, not exports or copies of conversation databases. Keep routine Git maintenance quiet; report material failures accurately.
```

Verify that both ownership and privacy match the intended destination before pushing. The recurring task is a separate check of saved files and does not replace the task's own Git work. This instruction covers working project files, not copying or exporting chat databases. Report an actual push or policy failure; routine success needs no extra interruption.

### Line 24

```text
For every new Codex project or working folder, complete Git onboarding as part of the task: preserve/add these project instructions, register the exact folder in the existing maintenance mapping, establish a verified private repository in the authorized account, and verify the pushed commit. A missing remote is setup work to complete, not a reason to leave publication pending. Respect existing history, active writers and publication ownership; report a concrete blocker when one prevents completion. Do not wait for the user or a later scheduled pass to notice the new folder.
```

A new work folder gets its Git onboarding during the task: apply the project instructions, register its exact resolved path, establish the right private remote and verify the pushed commit. Check current owners, writers and existing history first. If a genuine blocker prevents setup, describe it with the affected folder or repository.

### Line 26

```text
Do not edit, move, rename, delete, overwrite, or normalize existing project files as part of Git setup or maintenance. Only Git metadata and explicitly authorized instruction files may be changed for that purpose.
```

Source and working files are outside Git-maintenance edits. Git metadata can change, and an instruction file can be changed when explicitly authorized. This rule prevents a maintenance pass from becoming a file reorganization or formatting task.

### Line 29

```text
[First] requires this without having to repeat it in each task. For substantial project, development, data, repair, deployment or operational work, read the relevant entry in `%USERPROFILE%/.codex/task-directory/INDEX.md`, then the project's current handoff and applicable instructions. Apply `%USERPROFILE%/.codex/task-directory/WORKING-METHOD.md`. Do not load the entire task catalog or historical logs by default.
```

For substantial work, first resolve the right workflow in INDEX.md, then open that project's current handoff and instructions. Apply the rules in WORKING-METHOD.md. Read the relevant records for the task instead of ingesting the entire history. The rule is already standing, so [First] need not repeat it in each chat.

### Line 31

```text
Maintain the existing project documentation coherently at meaningful checkpoints and before completion, pause or handoff: an index; concise dated current progress/status; repeatable setup/run/validation/resume/recovery instructions; changes and decisions; and timestamped logs or links to evidence. Record exact working directories, local/server targets, inputs/outputs, prerequisites and actual validation. Clearly distinguish completed, verified, deployed, pending, blocked and deferred work. Never claim a process is running or a load/deployment succeeded from stale chat text alone. Small tasks may use sections in an existing document instead of creating many files. Routine factual conversation does not require a new packet.
```

The project retains five kinds of information: navigation, current status, a repeatable procedure, decisions, and dated evidence. Record where the work ran, which inputs and outputs were involved, the prerequisites and the actual validation. Local completion, a verified result, deployment, pending, blocked and deferred have different meanings. Historical claims need a current check before asserting live status. Small jobs can reuse headings in one file; routine factual questions need no packet.

### Line 33

```text
Organize by workflow, not one entry per chat: one chat can cover several unrelated workflows and one workflow can span several chats. Update the appropriate topic page and links in the personal task directory when work adds or changes a workflow, canonical index, runbook, location, skill or related chat. Preserve exact chat titles and verified IDs; explain each chat's relevant scope. Mark metadata-only discoveries as unreviewed. Reuse existing files; do not create competing indexes, duplicate histories, or move project files merely to organize them.
```

The organizing unit is the workflow. Map several chats to one workflow where appropriate, and a single chat to several subjects if it did several jobs. Update links when an index, runbook, path, skill or chat relationship changes. Keep the exact title and verified ID with a note on the part that matters. A title-only discovery stays unreviewed. Reuse canonical records rather than creating duplicate indexes or moving files.

### Line 35

```text
Keep current operating guidance distinct from dated evidence, reconcile newer user instructions with stale runbooks/skills, and preserve unrelated material. Honor owner-specific placement and deployment boundaries. Keep credentials, tokens and raw conversation histories out of documentation. Re-read shared files before bounded edits and preserve other tasks' active changes. Verify edited links and record concrete gaps. Follow existing safe Git/publication rules; do not stage unrelated work or claim unverified uploads.
```

Keep today's procedure and status distinct from prior results. Apply current user direction when an old skill or runbook conflicts. Preserve unrelated work and follow the owner and deployment boundaries. Keep secrets and raw chat history out of documentation. Read the shared file before changing it, keep concurrent edits, verify links and report gaps. Git should cover task-owned changes and any claimed upload must be verified.

### Line 37

```text
The desktop Codex Task Guide opens the personal task directory. Its daily reconciliation is a safety net, not a substitute for each task maintaining its own records. Do not start production jobs, mutate databases, deploy, or change access settings just to update this directory.
```

The shortcut opens the personal guide. Daily reconciliation helps find missing or stale links but does not do a project's documentation for it. Updating an index is not authorization to start a job, change SQL data, deploy, or alter permissions.

### Line 42

```text
Use the configured private project repository only after verifying its owner and visibility. A separate private guide archive may be used if the user authorizes it. Public publication and release of client-specific work require explicit approval. Preserve the user’s chosen working paths and synchronization settings.
```

Set this for the recipient’s own verified private repositories. The source desktop’s approvals and repo ownership do not carry over.

### Line 46

```text
Use short, descriptive ASCII names for new artifacts. Avoid repeating titles in nested folders. For SharePoint or OneDrive, keep decoded cloud paths within 400 characters and paths relative to the sync root conservatively within 330 characters. Add a stable short hash to resolve collisions. Check encoding, forbidden characters, and trailing dots or spaces. Preserve original titles and mappings. If this environment has its own cloud path repair map, consult it before reconciling renamed files. Changes to naming do not authorize syncing or moving files.
```

Keep new names short, descriptive and ASCII. The complete decoded cloud path has a 400-character ceiling; the relative path uses a 330-character working limit. A stable short hash can distinguish otherwise identical names. Check encoding, forbidden characters and trailing dots or spaces. Keep the exact original titles and mappings. Use the applicable repair map when comparing cloud and local names. This naming rule does not permit exclusions, deletion, relocation, cloud sync or repair.

### Line 50

```text
Use the current host’s USERPROFILE and its .codex/environment-profile.json for local paths. Preserve historical source paths and server addresses. Read TOKEN_TOOLS.md when you need installed tool details.
```

Use the receiving desktop’s actual paths. A profile states where things are on that machine.

### Line 52

```text
Reusable skills and instructions may be shared through reviewed, hash-verified additions and merges. Installed skill instructions do not prove that credentials, executables, browser connections, mail clients, SQL access, VPN access, project files, or dependencies are available. Verify the current target and prerequisites before using a workflow. Never substitute another machine's account, credentials, source tree, or live service just because a skill references it.
```

Share reusable instructions and skills in bounded, reviewed merges and verify matching files by hash. The file cannot grant an account, install a dependency or connect a service. Check the relevant executable, source, browser session, account and network on the receiving host first. A similar path on the other machine is not a substitute.

### Line 54

```text
Preserve business folder names and ownership. Use only the approved cloud access or transfer method. If there is a local path-repair map, check it before reconciling renamed files. A missing local file does not authorize synchronization, hydration or recreating an obsolete name.
```

Preserve existing paths and use the authorized access route. Consult a repair map only when this environment actually has one.

### Line 56

```text
Preserve both machines' live chat databases, sessions/history, authentication, installation IDs, browser profiles, runtime pipes, caches, and active settings separately. Never merge them by newest-file time, copy the whole .codex/AppData tree over the other host, or treat a machine backup as an environment installation. Keep backup writers in distinct per-machine namespaces, and do not run a restore or schedule merely to verify shared skills.
```

Each desktop keeps its own chat history, account and installation state, browser profiles, runtime connections, cache and active settings. Do not merge by file date, transplant whole app-data folders or use a backup as an installer. Keep backups in distinct machine namespaces and do not start a restore or schedule merely to test that copied guidance exists.

### Line 58

```text
Respect any active Git-maintenance or synchronization holds and other writers. A lock may belong to another host. Verify who owns the operation before enabling or resuming recurring work. A shared setup does not transfer permanent ownership.
```

Check for any active local or cross-host hold before maintenance. A new machine does not inherit someone else’s locks.

### Line 60

```text
Share operating guidance without duplicating active automations. Keep existing execution owners for production jobs and personal maintenance. Keep common project Markdown in its canonical directories. Use verified local paths for navigation. Review the actual publication and sync settings on this host before changing them.
```

Share methods while keeping existing job ownership and machine state separate. Confirm paths before adding links.

### Line 62

```text
Use token tools selectively. Do not enable global command rewriting, whole-conversation compression, provider redirection, automatic hooks, or persistent Caveman/Ponytail modes merely because a tool is installed. Tool availability is host-specific; continue normally when an optional tool is unavailable.
```

Keep optional token tools opt-in by task. Having them installed does not authorize global rewriting, whole-conversation compression, model-provider routing, automatic hooks or fixed style/simplification modes. Continue with ordinary tools when an optional one is unavailable.

### Line 64

```text
Check the VPN and service prerequisites on the desktop doing the work. Mark remote workflows unavailable until approved access is verified. A copied skill does not establish a working network connection.
```

Check VPN availability on the host doing the work. Record missing access as pending.

### Line 67

```text
For Codex's own interactive browsing, website inspection, login and browser-based acceptance testing, use the explicitly selected Chrome extension connected to [First]'s existing Chrome session. Prefer cua_repl with browser="chrome" and verify the provider type is extension. Do not use standalone mcp__playwright browser tools, Playwright CLI, a separately launched browser/profile, CDP, the in-app browser, or native desktop input for this work by default. Never take focus, resize [First]'s windows, or control his mouse/keyboard. If Chrome is unavailable or cannot perform the action, continue independent non-browser work and explain the concrete limitation; ask before switching browser-control methods. Do not launch another browser as a fallback.
```

The December 3 entry adds a concrete selection and verification rule to the November policy: use cua_repl with the specified Chrome connection and verify the provider is extension. Do not change window focus or size or start a replacement browser. If the required action is unavailable, report the limit, continue independent work, and ask before switching control methods.

### Line 69

```text
This rule concerns how Codex operates a browser while assisting [First]. It does not prohibit writing, debugging, or running Python scripts, application code, scrapers, or automated browser-test programs when that program work is requested. Do not misapply this preference as a ban on Playwright/Selenium libraries in requested programs. The Chrome extension may expose an API named playwright; that remains the Chrome connection, not a separate Playwright session. Use accessible Chrome actions where practical and describe the actual connection accurately.
```

The browser preference governs how Codex operates a browser while assisting. It does not constrain the implementation of an application or requested automated browser program. Playwright and Selenium remain available as program libraries. A Playwright-named extension interface is still the same authorized Chrome connection when verified. Prefer accessible actions and describe the actual route.

### Lines 71–75

```text
## Credentials

For tools that require stored credentials, use Windows DPAPI-protected files under %USERPROFILE%/.codex/credentials/. Use PSCredential Clixml .xml files or .dpapi blobs for API keys. Keep existing browser, OAuth and Windows sign-ins in their supported flows.
- If a new Windows credential is needed, ask the user to enter it in the native Windows PowerShell Get-Credential prompt, then save it with Export-Clixml. The user enters it into the Windows dialog rather than chat.
- Load a saved credential only at runtime inside the command that needs it, for example Import-Clixml and then -Credential. Keep credential values out of console output, logs, receipts and command-line arguments. Record only the credential file name and its purpose in the owning runbook.
```

Choose the existing sign-in method first. Use protected Windows files for credentials a local tool must load. The user supplies them through the native credential prompt. The project keeps a reference by name and purpose, and Codex loads the secret only inside the command that needs it.

### Lines 77–80

```text
## Skills

When a verified solution is likely to recur, use the skill creator to create or update the smallest applicable skill without waiting to be asked, and say what changed. Typical cases are a repair method, access pattern, deployment procedure, or proven fallback.
- Personal Codex skills for this setup are under %USERPROFILE%/.codex/skills/<name>/SKILL.md. Check discovery from a fresh chat and restart Codex only if the change requires it.
```

After a fix has actually worked and is likely to be needed again, encapsulate the repeatable steps in one skill. The fresh-session check shows that the skill is discoverable. The working method explains how to update the task guide and keep current targets in project records.

### Lines 82–89

```text
## Working practices

This annotated example grants no permissions. See the [setup prompts](../README.md#3-paste-one-setup-prompt) for the current delegation choice.

### Managing active work and incoming instructions

- Keep the current goal and unfinished commitments in view. A new message alone does not change their priority. Honor explicit stops, pauses and changes of direction immediately.
- Answer questions briefly and continue. A question alone does not authorize a change.
- Check urgency, dependencies and impact. Apply corrections and new constraints before the next affected action. Address urgent issues and blockers promptly while continuing independent work.
- Add each new deliverable to the existing plan or handoff at the earliest milestone that needs it. If a priority conflict cannot be resolved, ask one focused question and continue unaffected work.

- When the user authorizes delegation, use the lowest-cost available model adequate for bounded inventories, parsing, audits and bulk work. Keep architecture, coordination and final verification in the lead chat. Parallelize independent work with disjoint files and a handoff for each worker.
- Put long-running jobs in ordinary scripts or programs. Let the program run independently between checks, use its logs or status to verify progress, and use a monitor only when the work needs continued observation. Time spent running a script does not by itself consume model tokens.
- Answer questions without treating them as instructions to change anything. Continue work already authorized unless the user pauses, stops or redirects it.
- Before a material risky, destructive, production or deployment change outside the approved scope, explain the plan in plain English and get authorization. Read-only investigation and steps already authorized within scope do not need repeat approval.
- Carry the requested work through verified completion. Keep routine updates brief and surface material changes or blockers when the user needs them. Report the outcome, verification and any remaining blocker at the end.
- Check the actual source for claims about databases, servers, files or prior work. Ask when the necessary evidence is unavailable.
```

Delegate independent, bounded work where authorized, keep architecture and acceptance with the lead chat, and let long jobs run as ordinary programs between necessary checks. A question does not change scope. Approval is for risky work outside the current authorization. Verify the outcome from actual evidence.
