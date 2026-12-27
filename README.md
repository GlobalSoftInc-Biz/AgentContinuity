# AgentContinuity

A Windows starter kit from [Global Soft Inc](https://globalsoftinc.biz/) for picking up a project in a fresh Codex chat.

Start with a small project index. Link it to the latest handoff, evidence and decisions. When a new chat opens, it can find the next step without reading earlier conversations.

## Try it in two chats

Use a scratch project with fictional data. This exercise needs no installation or access to chat history.

1. Copy the [sample project](example/) into a scratch folder. Open that folder in Codex.
2. In the first chat, ask the following.

   > Read INDEX.md and the linked records. Record a proposal to change the report time to 8 AM. Keep the existing delivery decision and leave the schedule alone.

3. Start a fresh chat in that folder and ask the following.

   > Start at INDEX.md. What was tested? What did we approve? Can you schedule delivery now? What should happen next? Cite the records and make no changes.

The second chat should find the local test, distinguish the approved format from the proposed schedule, and flag the missing review. No job should run.

## Set up a real project

- **Start small.** Copy the [project template](templates/INDEX.md) into a private project and fill in the sections that matter. Keep its records out of a public fork.
- **Set up the Windows task guide.** Follow the [illustrated guide and setup prompts](https://globalsoftinc.biz/how-i-set-up-codex-so-the-next-chat-can-pick-up-the-work/). The guide covers ongoing documentation, a searchable task directory and optional tools.
- **Inspect the download.** The [versioned Windows kit](https://globalsoftinc.biz/codex-setup-downloads/codex-setup-kit-2026.12.13.1.zip) includes the templates, guide builder and optional local history inventory. Review `SETUP.md` before installing. Run the inventory only with permission. Keep generated indexes and local settings private.

### Verify the download in PowerShell

Run this from the folder containing the downloaded ZIP.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\codex-setup-kit-2026.12.13.1.zip
```

Expected SHA-256 for version `2026.12.13.1`

```text
9b103dfaa33da48778bd291e29b45593832501fb8943367a26cc1bc8b3d6d735
```

Stop if the value differs. The digest checks the download. A working setup still needs a fresh-chat test on your machine.

## Contribute

Try the exercise and [open an issue](https://github.com/GlobalSoftInc-Biz/AgentContinuity/issues) if the next chat misses a decision or loses track of evidence. Include a small fictional example. See the [contribution guide](CONTRIBUTING.md) for other ways to help.
