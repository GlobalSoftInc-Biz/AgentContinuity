# AgentContinuity

**AgentContinuity gives Codex a way to remember how you work, organize projects across conversations, and pick up where you left off.** It sets up a searchable task guide and teaches Codex to record decisions, corrections, and results while you work.

For example, you can open a new chat and ask, “Did we ever approve running that export every night?” Codex can find the project record, explain why you considered it, and tell you whether you approved it, what passed locally, and what still needs checking.

**You can start from scratch.** Codex builds the guide and can create missing project indexes, handoffs, and instructions. If you already have projects and documentation, Codex works with what you have and adds what’s missing.

[Read Robert Amaio’s original article with screenshots on Global Soft Inc](https://globalsoftinc.biz/how-i-set-up-codex-so-the-next-chat-can-pick-up-the-work/)

**[Start the Windows setup](#how-to-install-on-windows)** · [Ready for the first prompt?](#first-prompt) · [Finished setup? Open the second prompt](#second-prompt)

## How to install on Windows

**Use two Codex chats.** The first sets up your computer. The second confirms the setup works in a new chat and helps organize any existing work. Codex downloads the kit for you. You don’t need to clone this repository, download a ZIP yourself, or create configuration files by hand.

### Chat 1 — Set up your computer

1. **Open Codex.** Install or update the [ChatGPT desktop app](https://learn.chatgpt.com/docs/app) on Windows, sign in, and choose **Codex**.
2. **Check permissions.** Go to **Settings → General → Permissions**. Codex needs permission to save your personal guide outside the project folder. Use folder-specific approval when available. Choose **Full access** only if you want to allow broader access during setup.
3. **Connect Chrome.** Go to **Settings → Computer use → Google Chrome**. If the extension is installed, make sure Chrome is enabled. Otherwise, choose **Install** and add the [ChatGPT extension](https://chromewebstore.google.com/detail/chatgpt/hehggadaopoacecdllhhajmbjkdcmajg) to the Chrome profile you use.
4. **Choose a folder.** Select **Create project → Source folders → Add folder**. Use an existing folder or create an empty one called `Codex Setup`. Confirm the name, select **Create project**, and trust the folder you chose.
5. **Start a chat** under that project. Check that the message box shows **This computer** and the correct project.
6. **Send the first prompt.** Click the copy icon in the upper-right corner of the box below. In your Codex chat, press **Ctrl+V**, then **Enter**.

#### First prompt

```text
Set up my Codex environment in this Windows desktop chat. Follow
https://globalsoftinc.biz/codex-setup-downloads/codex-startup.txt to download
and verify the setup ZIP, then follow SETUP.md. Use the supplied AGENTS.md
reference to merge applicable missing guidance into my instructions. Preserve
my existing files, settings, and chats. Check the guide and tools, ask me when
you need a sign-in or approval, and leave a setup handoff.
```

Respond to any sign-in or approval requests, then wait for Codex to finish and tell you what it set up. If Codex asks you to restart the app, do that before continuing.

### Chat 2 — Verify the setup and bring in existing work

Open a **new chat in the same project**. This lets you check that Codex can find your instructions without relying on the first conversation. Use the copy icon again, then paste and send the prompt in that new chat.

#### Second prompt

```text
Read the setup handoff and confirm you loaded my new Codex instructions. Open
the task guide and verify its links. Find my existing projects and useful
chats, and add them to the appropriate workflows without moving folders or
copying history. Mark title-only discoveries as unreviewed and use project
files for current status. If I’m on a clean machine, verify the starter guide
and leave it ready for my first project.
```

### How to know you’re ready

Codex should show you where to open your task guide and search page. If you need help finding them, ask in the second chat, “Where is my task guide? Give me the links to open it and search it.”

| If you’re starting with… | What to expect |
| --- | --- |
| A clean computer or an empty folder | A starter guide with your working method, tools, and a place for projects. Codex can build the records for your first project when you start it. |
| Existing projects and chats | A guide organized by the work you do, with links to relevant projects and chats. Items found by title alone are marked for review. Your folders stay where they are. |

## What AgentContinuity does as you work

- **Finds the right information.** Each new chat reads your standing instructions in `AGENTS.md`. The task guide routes Codex by workflow to the relevant project records, even when the work spans many chats.
- **Captures decisions during discussion.** Codex saves useful findings and corrections as they emerge. It distinguishes proposed, approved, rejected, and superseded ideas and records why a decision changed.
- **Keeps evidence with the project.** Codex maintains the current status, next step, checks, and instructions for repeating or recovering the work. It distinguishes estimates from measurements and local results from live verification.
- **Reuses proven solutions.** Recurring fixes can become skills. Project-specific instructions stay with their projects. Shared tools and connections are documented once, with credentials kept out of the notes.
- **Uses tools selectively.** You can add Playwright for repeatable browser checks, RTK and Headroom for large command outputs, Ponytail for focused code changes, and Caveman for shorter updates.

## Files and examples

- [Annotated file reference](https://globalsoftinc.biz/codex-setup-downloads/reference/agents-reference.html) — see what each instruction does and when Codex uses it.
- [Windows setup kit](https://globalsoftinc.biz/codex-setup-downloads/codex-setup-kit-2026.12.13.1.zip) and [download instructions](https://globalsoftinc.biz/codex-setup-downloads/codex-startup.txt) — inspect the files the first prompt uses. They’re hosted by Global Soft Inc.
- [Sample project](example/) and [project template](templates/INDEX.md) — optional examples of the records Codex can create for you.

<details>
<summary>Optional checksum for a manual download</summary>

Run this from the folder containing the downloaded ZIP.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\codex-setup-kit-2026.12.13.1.zip
```

Expected SHA-256 for version `2026.12.13.1`

```text
9b103dfaa33da48778bd291e29b45593832501fb8943367a26cc1bc8b3d6d735
```

Stop if the value differs. The digest checks the download. A working setup still needs a fresh-chat test on your machine.

</details>

## Try it in two chats

<details>
<summary>Optional example after setup</summary>

For a short demonstration, open a private copy of the [fictional garden club project](example/) in Codex. In one chat, ask Codex to record a proposed change to the delivery time. In a new chat, ask what was approved and whether the report can be scheduled. Codex should find the approved CSV format and explain that delivery still needs approval.

</details>

## Contribute

[Report an issue](https://github.com/GlobalSoftInc-Biz/AgentContinuity/issues) or [read the contribution guide](CONTRIBUTING.md). Use fictional examples and keep your own project records, chat history, and credentials private.
