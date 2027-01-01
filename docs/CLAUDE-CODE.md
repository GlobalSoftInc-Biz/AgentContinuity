# Set up Claude Code on Windows

[Back to the README](../README.md) · [Illustrated guide](GUIDE.md) · [File reference](FILES.md)

You can use Claude Code alone or share the same project records with Codex. Use a local Claude Code session that can read a folder on your computer. A regular chat in a browser cannot do the local setup on its own.

## Open the downloaded folder

1. [Download AgentContinuity](https://github.com/GlobalSoftInc-Biz/AgentContinuity/archive/refs/heads/main.zip). Right-click the ZIP in File Explorer and select **Extract All**. If you already have this download, use it again.
2. Open the inner folder where **README.md**, **SETUP.md**, **kit** and **docs** appear together. Do not open the ZIP preview or just the kit folder.
3. Start Claude Code in that folder. On Windows you can right-click in the folder, select **Open in Terminal**, type `claude` and press Enter. If you need Claude Code, see [Anthropic’s quickstart](https://code.claude.com/docs/en/quickstart). Review the files before trusting a new folder.

## Pick one first prompt

**Before sending**, review the last sentence of the setup prompt. It allows this app to delegate independent work without asking each time. Remove that sentence to keep your current permissions. Each app needs its own authorization. To update an existing installation, use the latest ZIP and repeat the appropriate setup prompt with your existing guide.

### Claude Code is my first assistant

Use this if you have no guide yet. Claude Code builds the starter guide and adds the pointer to your personal instructions. No Codex account is required.

```text
Set up AgentContinuity for Claude Code on this computer.
Read SETUP.md in this extracted folder and follow the Claude Code steps.
Use the included kit. Reuse my task guide if I have one.
Otherwise build it for me. Preserve my existing instructions.
Tell me where to find my guide and the setup handoff.
I authorize the assistant to delegate independent work to subagents
or separate chats when supported and beneficial, without asking each time.
```

### I already use AgentContinuity in Codex

Use this to connect Claude Code to that guide. It also works in reverse if Claude Code came first and you are now setting up Codex.

```text
Connect this app to the AgentContinuity guide I already use.
Read SETUP.md in this extracted folder and follow the shared setup.
Find my existing guide and use it in place. Preserve both apps'
settings and instructions. Show me the guide and the handoff.
I authorize the assistant to delegate independent work to subagents
or separate chats when supported and beneficial, without asking each time.
```

The assistant should report the same absolute guide path you already use. If it cannot find the guide, give it the location from the first app’s setup handoff. If there are two possible guides, choose the one you want to keep before continuing.

## Start a fresh conversation

Wait for the handoff, exit the original session, and start Claude Code again in the same directory. Use a new session rather than resuming the original conversation.

```text
Read my AgentContinuity setup handoff. Show me which instructions
loaded and where to open the task guide and search page.
Check the guide links. If I have existing work, help me add the
projects I choose. Ask before reading chat history. If I am starting
fresh, show me how to begin my first project.
Confirm how you handle new requests during a task and whether
I authorized delegation for this app.
```

## What Claude Code reads

The normal user file is `~/.claude/CLAUDE.md`. A custom Claude configuration directory changes that location. The [starter rules](../kit/reference/Claude-starter.md) point to your guide. Project instructions remain in their project. Use `/memory` to see the files Claude Code loaded. See [Anthropic’s memory guide](https://code.claude.com/docs/en/memory).

A shared guide connects both tools to the same current records. It does not transfer private chat histories, assume identical tools or grant either app the other app’s permissions. The Codex history inventory is unnecessary for Claude Code.

## Example of switching apps

In your project, tell one assistant, “Record that the CSV passed locally and the team proposed Monday delivery. We haven’t approved the schedule.” Open that same project in the other app and ask, “What was verified, and can we start delivery?” The record should support the local result and show that scheduling still needs approval. Neither app should start a delivery job.
