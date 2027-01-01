# AgentContinuity setup for Windows

These instructions are for the assistant after a user requests installation. If you are reading on GitHub, start with [the download and chat prompts](README.md).

## Before writing anything

1. Read the assistant name and installation mode from the user’s prompt. Work on the intended local computer. Locate this file and its sibling `kit` directory. Treat the extracted repository as read-only installation material. It is not a work project. Do not register or sync it, run its examples, create a repository, or put a user's records here.
2. Read [the manifest](kit/manifest.json). Check the SHA-256 of every listed file against its bytes relative to `kit/`. Reject missing files, mismatches, links, paths outside the kit or unexpected executables. Do not run a file until it has been checked and inspected. If the kit is incomplete, ask for a fresh extraction. No separate setup download is needed.
3. Read the active assistant's personal instructions and look for a guide pointer. Respect `CODEX_HOME` and `CLAUDE_CONFIG_DIR`; default homes are `~/.codex` and `~/.claude`. Check for an existing guide in the locations named by the user or their instructions, then under the two homes in `task-directory`. Check only known locations needed for setup. Do not scan conversations, projects or unrelated folders. If two guides disagree, ask which to keep. Never merge by timestamp.
4. Preview the destination and changes. Use only the access granted. Preserve instructions, project files, history, credentials, settings, schedules and existing guide records. Stop at conflicts, missing rights or an installer requiring user action. Never treat sample preferences or previous approvals as the user's authorization.

## Choose the requested path

### Codex

Use the effective user instructions in the Codex home. A nonempty `AGENTS.override.md` takes precedence over `AGENTS.md`. Preserve the effective file and merge only the missing [Codex starter rules](kit/reference/Codex-starter.md). With no instructions, create the personal `AGENTS.md`. For a first install with no guide, use `task-directory` inside the Codex home.

### Claude Code

Use the active Claude Code user's `CLAUDE.md`, normally `~/.claude/CLAUDE.md`. Merge only the missing [Claude Code starter rules](kit/reference/Claude-starter.md). If absent, create that personal file. For a first install with no guide, use `task-directory` inside the Claude configuration directory. Claude Code can use the kit without Codex, a Codex login or any Codex history database.

### Shared setup

Find the first app's current guide and handoff. If absent, ask for the location or have the user finish the first setup. Never create a second guide in this mode. Use only the section above for the app being connected. Set its pointer to the same absolute guide path. Leave the other app's instructions, permissions, settings, sign-ins, history, hooks and integrations alone. Respect project rules in each app. Never globally import the other app's private permissions.

## Apply the user's choice in this app

Install the active-work rules from the selected starter. Replace `[DELEGATION]` with [Independent work](kit/reference/Independent-work.md) only when the user authorizes ongoing delegation in this app. The last sentence of each standard setup prompt grants that permission. Reading a file or connecting to another app's guide grants nothing. If omitted, remove the placeholder and leave existing permissions alone. Honor stricter instructions. A user can revoke this grant by asking you to remove just the Independent work subsection from this app's AgentContinuity section.

For an upgrade, reuse the current guide and merge only missing rules inside the marked section. In an existing `WORKING-METHOD.md`, merge the [Active work and commitments](kit/task-directory/WORKING-METHOD.md#active-work-and-commitments) section once, preserving local edits. If the guide cannot be edited, report the gap. Keep the user's follow-up settings unchanged.

## Build or reuse the guide

1. For a new guide, create the chosen directory and copy the contents of [kit/task-directory](kit/task-directory/) there. For a populated guide, compare first and add only missing applicable files or links. Never replace existing scripts, catalogs, metadata, workflow entries or populated instructions. For a shared setup with a working guide, keep its current builder, structure and records. The optional Codex inventory helper is for compatible Codex installs only. Omit it on a Claude-only installation.
2. Adapt the new starter rules to the actual absolute path. Replace `[GUIDE]` in the starter text before merging. Keep one clearly marked AgentContinuity section. On later runs update only that section if needed. Leave the downloaded sources untouched. The long annotated Codex profile is background reading only. Do not adopt its example permissions, schedules or machine-specific defaults.
3. Check for Python 3.10+ and the Python `Markdown` package. Prefer an existing working interpreter. If Python is present but Markdown is missing, ask before using an isolated virtual environment and installing Markdown. Never modify a global environment. If the renderer cannot run, keep the Markdown guide usable and record what remains. Ask before adding optional [tools](kit/TOOLS.md). None of the add-ons is required.
4. Build a new guide by running the chosen Python interpreter with `build_guide.py` **in the installed guide directory only**. For an existing guide follow its own build procedure when necessary. Confirm `INDEX.html` and `SEARCH.html` exist, inspect the links, and show their local paths. The search page can start without chat entries. Record the chosen interpreter and refresh instructions. Offer a desktop shortcut only if desired.
5. Write or update a concise `SETUP-HANDOFF.md` inside the installed guide. Record whether delegation was authorized for this app, the time, app, guide path, effective instruction file, files created or sections merged, checks, deferred work and how to resume or undo. Preserve prior setup notes for the other app. No secrets. Tell the user how to open the guide. Ask them to start a fresh chat using [the second prompt](README.md#4-start-a-new-chat).

## In the fresh chat

Confirm that the priority rules, commitment tracking and actual delegation choice match the setup request. Verify the personal pointer loaded and follow it to the handoff before relying on any old conversation. If absent, inspect the applicable instruction path and any overrides. In Claude Code, use `/memory` to inspect loaded files. Do not claim a fresh session was checked in the setup chat.

For projects the user selects, locate existing records first. Create missing records in the project using the [example structure](templates/INDEX.md) as a starting point. Add the workflow and project link to the guide. An empty machine is ready when the guide works and can accept a first project. Do not invent projects. Only inspect prior chats with permission. A title alone is unreviewed. Keep the original files where they are.

## Resume and undo

After an interruption, inspect the handoff and existing files, then continue from the first incomplete item. Avoid duplicate instruction blocks. To disconnect one app, remove only its marked AgentContinuity section with the user's approval. Leave shared records in place. Never remove a shared guide, project files or unrelated configuration as part of recovery.
