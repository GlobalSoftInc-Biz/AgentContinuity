# AgentContinuity for Windows

**Robert Amaio · Global Soft Inc**  
[Download ZIP](https://github.com/GlobalSoftInc-Biz/AgentContinuity/archive/refs/heads/main.zip) · [PDF edition](AgentContinuity.pdf) · [Claude Code](CLAUDE-CODE.md) · [File reference](FILES.md)

[Get started](#get-started) · [Codex with screenshots](#codex-with-screenshots) · [Claude Code setup](#claude-code-setup) · [Use both](#use-both) · [Your next chat](#your-next-chat) · [How it works](#how-it-works)

## Get started

You can set up AgentContinuity in two conversations. Your first chat builds a personal task guide or connects to an existing one. Your next chat shows you what it can find without relying on the first conversation.

**1. Download this repository.** Choose **Code → Download ZIP** on GitHub. In File Explorer, right-click the ZIP, choose **Extract All** and open the extracted folder. You can keep it in Downloads. Your personal guide will live separately.

**2. Find the right folder.** Look for the files below at the same level. Windows may put them one folder deeper than you expect.

```text
AgentContinuity-main/
  README.md         Start here and copy the prompts
  SETUP.md          Instructions the assistant will follow
  kit/              Guide builder, templates and app instructions
  docs/             Illustrated guide and PDF
  example/          Fictional project
  templates/        Example project index
```

**3. Choose your app.** Open this folder in Codex or Claude Code. If you already have a guide and are adding the other assistant, jump to [Use both](#use-both). Copy just one first prompt. You do not have to build a folder structure, edit settings files by hand, or download a separate installer.

## Codex with screenshots

### 1. Open the desktop app

Install or update the [ChatGPT desktop app for Windows](https://learn.chatgpt.com/docs/app), sign in and choose **Codex**. Use the computer where you want to keep your work.

### 2. Check permissions

Choose **Settings → General → Permissions**. The assistant needs your approval to write its personal guide outside the extracted folder. Use a folder-specific permission where available. The broader **Full access** setting shown here is optional.

![General permissions in the desktop app](images/setup-general-full-access.png)

### 3. Connect your browser if needed

For work in your existing Chrome profile, open **Settings → Computer use → Google Chrome**. If installed, check the switch. Otherwise select **Install** or use the [official Chrome extension](https://chromewebstore.google.com/detail/chatgpt/hehggadaopoacecdllhhajmbjkdcmajg). Desktop, Excel and Word controls are separate choices. Reading the downloaded files requires no browser control.

![Chrome extension and desktop app controls](images/setup-computer-use.png)

### 4. Select the extracted folder

Choose **Create project → Source folders → Add folder**. Select the folder containing `SETUP.md`, confirm the name and choose **Create project**. Trust the folder only after reviewing it. The older screenshot uses “Marketing” as an example. For this edition, select **AgentContinuity-main**.

![Create project dialog with Add folder and Create project](images/setup-create-project.png)

### 5. Start the local chat

Check that the composer shows **This computer** and your extracted project folder. Use the permissions you chose for setup.

![Local chat with This computer selected](images/setup-chat-ready.png)

![Chat approval choices](images/setup-chat-full-access.png)

### 6. Send this prompt

**Before sending**, review the last sentence of the setup prompt. It allows this app to delegate independent work without asking each time. Remove that sentence to keep your current permissions. Each app needs its own authorization. To update an existing installation, use the latest ZIP and repeat the appropriate setup prompt with your existing guide.

Copy the entire box into Codex and press Enter. The assistant uses the files already on your computer.

```text
Set up AgentContinuity for Codex on this computer.
Read SETUP.md in this extracted folder and follow the Codex steps.
Use the included kit. Keep my existing settings and project files.
Create anything missing, then tell me where to find my guide
and the setup handoff.
I authorize the assistant to delegate independent work to subagents
or separate chats when supported and beneficial, without asking each time.
```

Wait for the handoff and continue to [Your next chat](#your-next-chat).

## Claude Code setup

The last sentence allows ongoing delegation in Claude Code. Remove it to keep current permissions.

Open the extracted folder in Claude Code. In a Windows terminal opened in that folder, you can start it with `claude`. Sign in if asked. You do not need Codex. Use this prompt when setting up your first assistant.

```text
Set up AgentContinuity for Claude Code on this computer.
Read SETUP.md in this extracted folder and follow the Claude Code steps.
Use the included kit. Reuse my task guide if I have one.
Otherwise build it for me. Preserve my existing instructions.
Tell me where to find my guide and the setup handoff.
I authorize the assistant to delegate independent work to subagents
or separate chats when supported and beneficial, without asking each time.
```

Wait for the handoff and go to [Your next chat](#your-next-chat). The [Claude Code guide](CLAUDE-CODE.md) explains file locations and how to check what loaded.

## Use both

The last sentence allows ongoing delegation in the second app only. Remove it to keep current permissions.

Complete one app’s setup first. Then open the same downloaded folder with the other app. Send this instead of its first-install prompt.

```text
Connect this app to the AgentContinuity guide I already use.
Read SETUP.md in this extracted folder and follow the shared setup.
Find my existing guide and use it in place. Preserve both apps'
settings and instructions. Show me the guide and the handoff.
I authorize the assistant to delegate independent work to subagents
or separate chats when supported and beneficial, without asking each time.
```

The second app should use the original guide path. Each keeps its own login, tools and personal instructions. The project records and decisions stay in one place. When both apps work on a project, have each read the latest handoff before writing and avoid simultaneous edits to the same record.

## Your next chat

Respond to any approval requests and wait for setup to finish. Restart the app if asked. Open a fresh conversation in the same folder. Use this prompt in the assistant you just set up.

```text
Read my AgentContinuity setup handoff. Show me which instructions
loaded and where to open the task guide and search page.
Check the guide links. If I have existing work, help me add the
projects I choose. Ask before reading chat history. If I am starting
fresh, show me how to begin my first project.
Confirm how you handle new requests during a task and whether
I authorized delegation for this app.
```

You should get links to the personal guide and search page. On a clean desktop the starter guide already covers the working method, available tools and project map. An empty project list is normal. When you open your first real project, ask the assistant to add it and create any missing records. Keep private work outside the downloaded folder.

For an established desktop, choose the projects to connect. A chat title alone is an unreviewed lead. Ask your assistant to consult the project records for current status. It should preserve your existing files, folder names and conversations.

## Adding work during a task

A follow-up reaches the assistant according to your app settings. You can leave Codex on Steer. The assistant answers questions and continues the current task. It handles urgent corrections before the next affected step. An explicit stop or change of direction takes effect immediately.

For example, while a report is being built, ask for installation notes by delivery. The lead keeps building the report and records the notes in the handoff. With permission and available workers, it can assign the notes separately. Otherwise it writes them before delivery. The lead verifies both results and records any blockers. A fresh chat checks the same handoff to resume.

To check your setup, ask how the assistant would handle that example without starting any work. It should identify the current goal, the owner of the notes and when they must be ready.

## How it works

### Find work by subject

One conversation might cover two unrelated tasks. One project might span ten conversations. AgentContinuity organizes the guide by workflow so you can ask about the work without remembering its chat title.

| When you open a new chat | What the assistant looks for |
| --- | --- |
| Personal instructions | Codex reads its active `AGENTS.md` or override. Claude Code reads its user `CLAUDE.md`. Each points to the same guide when connected. |
| Task guide | `INDEX.md` identifies the workflow and points to the project. |
| Project records | The assistant opens only the relevant handoff, decision, instructions or evidence. |
| Current work | It checks what changed and what still needs verification before acting. |

### Save the reason while you are discussing it

A team can spend an afternoon comparing a scheduled export with a manual one. During that discussion, the assistant records the useful trade-offs, corrects bad assumptions, labels estimates and captures measured results separately. It leaves out raw conversation history. A week later, you can ask why the schedule was considered.

> **Example handoff · Nightly export**
>
> **Verified locally** — Tuesday’s export produced the expected columns. The project records the command and result.  
> **Proposed** — Nightly delivery could save a manual step. Nobody has approved the schedule.  
> **Pending** — The deployed page still needs to be checked.  
> **Checkpoint** — The change was committed and verified in the approved private repository.  
> **Resume** — Open the deployed page and compare the output.

The next chat can explain the proposal without scheduling anything. Use **proposed** for an idea, **approved** for an authorized action, **rejected** for a declined option with its reason, and **superseded** for a decision replaced by a newer one. Link to the replacement.

### Keep four useful records

1. **Project index.** A short map to current records. The assistant creates it if missing.
2. **Status and handoff.** What worked, what failed, what is still open and the next action.
3. **Runbook.** Prerequisites, commands, checks, expected results and recovery steps.
4. **Decisions and evidence.** What was proposed, why the choice changed and what the checks showed. For authorized Git work, include the verified commit and publication state.

Small projects can keep all four in a single file. Split out a section when it becomes hard to find. The [sample project](../example/) illustrates the structure.

### Use tools only when they help

The core is the personal instructions, task guide and project records. The local guide renderer uses Python and Markdown. Connect your browser when a task requires it. Optional tools include Playwright for repeatable browser checks, RTK and Headroom for repetitive output, Ponytail for bounded changes and Caveman for short updates. Return to original evidence for failures and decisions.

Record a one-project connection in its runbook. Document a shared connection once in the guide and link to it. Leave sign-ins with the original account. Use protected credential storage and keep only the credential’s purpose and reference in documentation.

Save repeatable, proven procedures as skills when appropriate. If you authorize delegation, assign independent, bounded tasks to a suitable model. Keep design, review and final verification with the lead assistant. Run long jobs as ordinary scripts and use dated logs to establish their actual status.

## If something is missing

| Symptom | What to ask your assistant |
| --- | --- |
| Cannot find SETUP.md | “Show me the current directory.” Open the inner extracted folder with that file. |
| Missing permission | “Show me the exact path you need to write.” Approve only the intended location. |
| Guide works but search is missing | “Check the guide’s Python interpreter and Markdown package. Resume the local build from the handoff.” |
| New chat misses the guide | “Show me the active instruction file and the guide path it references.” Check for overrides and open a fresh session. |
| The two assistants show different projects | “Compare the guide paths without changing anything.” Choose the correct guide before reconnecting. |

[Explore the annotated files](FILES.md) · [Return to the installation prompts](../README.md)
