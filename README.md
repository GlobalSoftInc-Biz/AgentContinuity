# AgentContinuity

**Keep your work moving across Codex and Claude Code.** AgentContinuity sets up a searchable guide to your projects and teaches your assistant to save decisions, evidence and next steps while you work. A fresh chat can pick up where the last one stopped, even when you switch assistants.

Start with an empty folder or bring your existing projects. Your assistant builds missing indexes and handoffs for you.

**[Download the repository ZIP](https://github.com/GlobalSoftInc-Biz/AgentContinuity/archive/refs/heads/main.zip)** · [Illustrated PDF](docs/AgentContinuity.pdf) · [Read the guide on GitHub](docs/GUIDE.md)

## 1. Download and extract

You need Codex or Claude Code on your Windows computer. The assistant checks for Python and its Markdown package and asks if anything is missing.

On Windows, click **Download the repository ZIP** above or choose **Code → Download ZIP**. In File Explorer, right-click the ZIP and choose **Extract All**.

Open the extracted folder named `AgentContinuity-main`. You have the right folder when you see **SETUP.md**, **README.md** and **kit** together. No Git command or second download is needed.

## 2. Open that folder in your app

| App | What to do |
| --- | --- |
| **Codex** | Choose **Create project → Add folder**, select the extracted folder and start a chat on **This computer**. |
| **Claude Code** | Open the extracted folder in Claude Code. Or right-click inside it, choose **Open in Terminal**, type `claude` and press Enter. |

**Using both?** Set up one app first. Once it works, open the same extracted folder in the other app and use [Connect a second app](#connect-a-second-app).

## 3. Paste one setup prompt

Choose the box for your app. Use the copy button on GitHub, paste the text into your chat and send it. Wait for the setup handoff.

**Before sending**, review the last sentence of the setup prompt. It allows this app to delegate independent work without asking each time. Remove that sentence to keep your current permissions. Each app needs its own authorization. To update an existing installation, use the latest ZIP and repeat the appropriate setup prompt with your existing guide.

### Codex

```text
Set up AgentContinuity for Codex on this computer.
Read SETUP.md in this extracted folder and follow the Codex steps.
Use the included kit. Keep my existing settings and project files.
Create anything missing, then tell me where to find my guide
and the setup handoff.
I authorize the assistant to delegate independent work to subagents
or separate chats when supported and beneficial, without asking each time.
```

### Claude Code

```text
Set up AgentContinuity for Claude Code on this computer.
Read SETUP.md in this extracted folder and follow the Claude Code steps.
Use the included kit. Reuse my task guide if I have one.
Otherwise build it for me. Preserve my existing instructions.
Tell me where to find my guide and the setup handoff.
I authorize the assistant to delegate independent work to subagents
or separate chats when supported and beneficial, without asking each time.
```

### Connect a second app

Use this only when your first app already has a guide.

```text
Connect this app to the AgentContinuity guide I already use.
Read SETUP.md in this extracted folder and follow the shared setup.
Find my existing guide and use it in place. Preserve both apps'
settings and instructions. Show me the guide and the handoff.
I authorize the assistant to delegate independent work to subagents
or separate chats when supported and beneficial, without asking each time.
```

## 4. Start a new chat

Stay in the same folder. Start a **fresh chat** in the app you just set up and send this prompt. It works in either app.

```text
Read my AgentContinuity setup handoff. Show me which instructions
loaded and where to open the task guide and search page.
Check the guide links. If I have existing work, help me add the
projects I choose. Ask before reading chat history. If I am starting
fresh, show me how to begin my first project.
Confirm how you handle new requests during a task and whether
I authorized delegation for this app.
```

**You’re ready** when the new chat finds your personal guide, opens the index and shows you where to search. A new guide can have zero projects. Open a real project and say, “Add this project to my guide and create any missing records.”

If setup stalls, check that you opened the folder containing `SETUP.md`. Ask the assistant to read its handoff and continue from the first unfinished step.

## What keeps working after setup

- **Keep the goal in view.** Ask a question or add a deliverable while work continues. The assistant tracks who owns it, when it is needed and how to verify it. Explicit stops and changes of direction take effect immediately.

- **One guide across projects.** Find a workflow by subject, even when it spans several conversations.
- **Decisions with reasons.** See what was proposed, approved, rejected or replaced. Keep a proposal separate from permission to act.
- **Evidence and recovery.** Check what passed locally, what was verified live and how to repeat or recover the work.
- **Reusable methods.** Capture recurring fixes and select optional tools when they help. Keep personal records and credentials private.

## Try it in two chats

Ask one chat to record a proposed delivery time for the [fictional garden club report](example/). In a fresh chat, ask whether delivery was approved. The CSV format was approved. Scheduling is still pending.

## Learn more

[How it works](docs/GUIDE.md) · [Claude Code and shared setups](docs/CLAUDE-CODE.md) · [File reference](docs/FILES.md) · [Sample project index](templates/INDEX.md)

[Robert Amaio’s original Global Soft article](https://globalsoftinc.biz/how-i-set-up-codex-so-the-next-chat-can-pick-up-the-work/) explains the original Codex method. For this GitHub edition, use the prompts above.

## Contribute

[Report an issue](https://github.com/GlobalSoftInc-Biz/AgentContinuity/issues) or [read the contribution guide](CONTRIBUTING.md). Use fictional examples and keep your own project records, chats and credentials private.
