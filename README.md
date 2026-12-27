# AgentContinuity

**Set up Codex once so a fresh chat can pick up work across your projects.** AgentContinuity gives Codex standing instructions for how you work, a searchable guide to your projects and a way to keep decisions, evidence and next steps current as you work.

Suppose one chat checks an export, another discusses running it nightly, and a third picks up the work a week later. That third chat can tell you the export passed locally, why a nightly run was proposed, who still needs to approve it and what remains to be checked. You can ask what happened without hunting through old conversations.

**You can start with an empty folder.** Codex builds the guide and creates project indexes as needed. If you already have projects, instructions or documentation, Codex works with what’s there. You don’t need to write configuration files, clone this repository or install Git to get started.

[Read Robert Amaio’s full illustrated article on Global Soft Inc](https://globalsoftinc.biz/how-i-set-up-codex-so-the-next-chat-can-pick-up-the-work/) · [Explore the annotated files](https://globalsoftinc.biz/codex-setup-downloads/reference/agents-reference.html)

## Install on Windows

Use two chats on the computer you want to set up. The first builds your environment. The second checks what a new chat can find and connects your existing work.

### 1. Open Codex

Install or update the [ChatGPT desktop app](https://learn.chatgpt.com/docs/app), sign in and open **Codex**.

### 2. Check permissions

Open **Settings → General → Permissions**. Codex needs permission to save your personal guide outside the project folder. Approve that folder when available. Choose **Full access** only if you want to grant broader access for setup.

### 3. Connect Chrome

Open **Settings → Computer use → Google Chrome**. If the browser extension is installed, check that Chrome is enabled. Otherwise choose **Install** or add the [official ChatGPT extension](https://chromewebstore.google.com/detail/chatgpt/hehggadaopoacecdllhhajmbjkdcmajg) to the Chrome profile you use.

### 4. Choose a folder

Select **Create project → Source folders → Add folder**. Choose an existing folder or create an empty one called `Codex Setup`. Confirm the folder and project name, select **Create project**, and trust the folder you chose.

### 5. Start the setup chat

Open a new chat under that project. Check that the composer shows **This computer**, the correct project and the permissions you chose.

### 6. Copy this into the first chat

```text
Set up my Codex environment on this Windows desktop.
Use https://globalsoftinc.biz/codex-setup-downloads/codex-startup.txt
to download and verify the kit, then read and follow SETUP.md.

Build my personal task guide, including its index and search page.
Use the AGENTS.md reference to add missing instructions. Keep my
existing files, settings, chats and rules. Ask about any conflicts.
Check the tools and ask me about optional installations, sign-ins
or approvals. Leave a handoff with the guide location, what you
completed and anything still pending.
```

Codex downloads the kit for you. Wait for the handoff. Restart the app if prompted.

### Open a fresh chat in the same project

Copy this into the **new** chat so it can check that the instructions loaded.

```text
Read the setup handoff and confirm which instructions loaded.
Open my task guide and check its links and search page.

If I have existing work, use my project files and authorized chat
history to organize it by workflow. Create missing project indexes
and handoffs where needed. Reuse existing documentation. Keep my
folders in place and leave chat histories where they are. Mark
anything identified only by a chat title as unreviewed.

If this is a clean machine, show me the starter guide and how
you will add my first project when I begin work.
```

**What you should see** — Codex gives you the location of your personal guide, including `INDEX.html` and `SEARCH.html`. On a clean machine, the guide already explains the working method and tools. Your list of projects can be empty. On an established machine, ask which project records it found, which it created and what still needs review.

## What changes in everyday work

- **Find work by subject.** A workflow can span many chats, and one chat can cover several projects. The guide leads Codex to the relevant project records and the specific sections it needs.
- **Save decisions during discussion.** Codex records findings, corrections and trade-offs as they emerge. It tracks proposals, approvals, rejections and later changes separately.
- **Resume from evidence.** Project handoffs say what passed, where it was checked, what remains open and how to continue. Runbooks preserve repeatable steps and recovery instructions.
- **Reuse what works.** Codex can save a recurring solution as a skill and document shared tools once. Credentials stay out of project notes. Private Git checkpoints can preserve the work when you authorize them.
- **Choose tools as needed.** The guide covers Chrome for interactive browsing, Playwright for repeatable browser checks, RTK and Headroom for large outputs, and Ponytail and Caveman for focused coding and brief updates.

## Inspect the setup files

The setup prompt retrieves the Windows kit from Global Soft Inc. The GitHub **Code → Download ZIP** option downloads the repository examples and documentation. For the installer files, use the links below.

[Download the Windows kit](https://globalsoftinc.biz/codex-setup-downloads/codex-setup-kit-2026.12.13.1.zip) · [Read the download instructions](https://globalsoftinc.biz/codex-setup-downloads/codex-startup.txt) · [Inspect the optional project template](templates/INDEX.md)

### Optional download verification in PowerShell

Run this from the folder containing the downloaded ZIP.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\codex-setup-kit-2026.12.13.1.zip
```

Expected SHA-256 for version `2026.12.13.1`

```text
9b103dfaa33da48778bd291e29b45593832501fb8943367a26cc1bc8b3d6d735
```

Stop if the value differs. The digest checks the download. A working setup still needs a fresh-chat test on your machine.

## Try it in two chats

This optional example uses fictional data. This exercise needs no installation or access to chat history.

1. Copy the [sample project](example/) into a scratch folder. Open that folder in Codex.
2. In the first chat, ask the following.

   > Read INDEX.md and the linked records. Record a proposal to change the report time to 8 AM. Keep the existing delivery decision and leave the schedule alone.

3. Start a fresh chat in that folder and ask the following.

   > Start at INDEX.md. What was tested? What did we approve? Can you schedule delivery now? What should happen next? Cite the records and make no changes.

The second chat should find the local test, distinguish the approved format from the proposed schedule, and flag the missing review. No job should run.

## Contribute

Try the exercise and [open an issue](https://github.com/GlobalSoftInc-Biz/AgentContinuity/issues) if the next chat misses a decision or loses track of evidence. Include a small fictional example. See the [contribution guide](CONTRIBUTING.md) for other ways to help.
