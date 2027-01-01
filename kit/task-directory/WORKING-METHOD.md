# Standing documentation and tracking method

This cross-project working method keeps instructions, current status and evidence in the right places. Project ownership, live-operation scope and explicit instructions still apply.

## Organize by workflow, not by chat

Use a stable workflow identifier and plain-English purpose. One chat may implement several workflows; one workflow may span many chats. Keep the real chat title verbatim and explain the relevant topic/date or document beside the link. Do not rename, move or archive chats merely to improve this index.

The root directory is a small navigation map. Topic pages link canonical project indexes. The metadata catalog is a discovery aid, not proof of scope, completion or live health.

When setting up a new tool or connection, look for an existing workflow or runbook that owns it and update that record if it exists. If several projects share the connection, record it once under the relevant shared topic and link to it from those projects. If only one project uses it, put it in that project's runbook. If no topic fits, create a topic page and add a row to `INDEX.md`. Record how to use and verify the setup, and keep secrets in the approved credential store.

## Continuous documentation during discussion

Start at [the workflow map](INDEX.md). Open the relevant topic, the project README or existing index, and only the sections needed for this task. Keep detailed knowledge in that project. Reuse existing sections. Split a topic into a linked Markdown file when it becomes hard to navigate.

At each meaningful finding, proposed approach, user correction or decision, update the appropriate record before the next substantive reply or change of subject. Research and planning count even when no code changes. Capture the useful result in a few lines, including evidence, trade-offs, costs or performance where relevant, limitations and open questions. Distinguish measurements from estimates. Label proposals, approvals, rejections and superseded guidance separately. Preserve the reason a choice changed. Recording an idea never authorizes implementation.

The lead consolidates delegated findings and records unresolved gaps. Before handoff, verify the index links and check that another chat could identify the latest decision and next step. Update the task guide when navigation or scope changes. Avoid transcripts and duplicate logs. Respect explicit requests to pause or make no changes. Routine answers with no reusable project knowledge need no new record.

## Active work and commitments

Use the existing plan or handoff. Keep the goal, current step and next check visible. For each accepted addition, record its priority, owner, dependencies, when it is needed and how to verify it. Keep proposals separate.

Before switching work, save the exact resume point. On resuming, when a worker reports back and at each milestone, review outstanding commitments, check the evidence and choose the next action. Keep the original work moving while independent assignments run. If an assignment fails, the lead takes it back or reassigns it.

Before declaring the goal complete, verify the original outcome and every accepted addition. Identify any remaining blocker and the next action. Assignment alone does not count as completion.

## Minimum durable record for substantial work

Reuse existing documents and filenames. Do not generate a second competing INDEX or a new dated hierarchy on every turn. A small task can keep these sections in one file; larger projects can separate them.

| Record | Required content |
|---|---|
| Entry index | Purpose, workspace/owner, workflow ID, related chats, current-state document, runbook and logs |
| Current status/handoff | Updated time and timezone; objective; completed/verified work; pending/blocked/deferred items; precise next action; active process/job/run IDs only when observed |
| Reproducible runbook | Prerequisites, exact working directory, environment/dependencies, input/output paths, ordered commands, expected results, restart/resume, stop conditions, validation and recovery |
| Change/decision record | What changed, why, material alternatives/constraints, local vs deployed state, affected files and accepted evidence |
| Progress/evidence log | Timestamp, action, target, outcome/error, row counts/hashes/receipts as appropriate; no secrets; link larger evidence instead of duplicating it |

Document authentication mechanisms and where protected configuration lives, never secret values. Log actions/results and decision rationale, not private reasoning or conversation transcripts.

## Workflow lifecycle

1. At start/resume, read the applicable agent instructions and placement policy, this directory's relevant topic, then the canonical current handoff. Verify current target/machine/database and reconcile conflicting dated guidance.
2. Record the task's scope and intended validation. Discover prior scripts and runbooks before recreating them. Do not execute a historical command simply because an index mentions it.
3. At meaningful checkpoints, update owned status and runbook sections and append evidence. Record errors and incomplete work honestly.
4. Before ending or pausing, leave a usable continuation point. Include actual commands needed to resume, what not to repeat, last verified result, and outstanding approvals/decisions.
5. Verify local links, paths and command/document consistency. Update the workflow-to-chat mapping and root directory only when navigation changes.
6. Save task-owned changes under existing safe Git rules; do not take over other staged work or locks.

A documentation-only update must not run production jobs to demonstrate a command. A runbook is not a replacement for testing; tests are not a replacement for a runbook.

## Keep current state distinct from history

Use a concise current-state entry point and append-only dated progress evidence. Correct the maintained operating guide coherently when behavior changes, rather than accumulating contradictory “correction” footnotes. Preserve history and link the evidence that superseded it; never silently rewrite old outcomes.

Avoid duplicating mutable counts in global pages. Label observation time, measurement (source rows vs distinct entities), environment and validation scope. “Running”, “uploaded”, “tested” and “complete” require appropriate evidence. Cross-machine clock offsets can affect timestamp comparisons.

## Skills versus project instructions

The active assistant's instructions set standing behavior. Project runbooks hold exact procedures and live targets. Skills contain reusable methods and point to current project instructions. Do not create one skill per chat or embed volatile process IDs, tokens, queue paths or database targets in general guidance.

Resolve mismatches in the owning workflow. For example, a newer local-only project handoff takes precedence over an older skill default for a remote database.

## Shared editing and maintenance

Keep edits bounded to the owning workflow section. Re-read shared files immediately before patching; preserve others' changes. Use short updates and links instead of copying whole logs into the central directory. If an active writer conflicts, record a pending entry and retry at the next checkpoint; never overwrite it.

When navigation changes, rebuild the guide from its installed directory with the interpreter recorded in SETUP-HANDOFF.md. Run `python build_guide.py` if that interpreter is on PATH. Check the local index and search results. The Markdown files are the sources. The generated pages are private. Keep recovery and publication separate.

## New chats and shared guides

Your app's personal instructions locate this guide. Use the project instructions for the selected app. When two assistants share a guide, keep one handoff for the project. Before each edit, read the current record again. Carry over the latest decision, its reason and the unresolved questions. Keep all integrations and account settings separate.

The optional Codex inventory helper is not needed for search. Only use it with explicit permission on a compatible Codex desktop. It can regenerate catalogs. Check its inputs and protect curated entries first. Claude Code users should maintain workflow and project links directly. Never import transcripts into a guide.

## Access and tools

Only use connections available to this user and authorized for this task. Ask before changing a browser, tool or access setting. Keep protected sign-ins on their original computer. Never infer Git publication or a schedule from an example. Keep live operational work separate from maintaining documentation.

## Apply the credential, skill and working-practice rules

- When a tool needs a saved credential, use the receiving user's protected sign-in or the Windows credential prompt as appropriate. For a saved Windows credential, the runbook records its file name and purpose. The assistant retrieves it inside the command. Keep all supplied values out of chat and project documents.
- After a recurring task has a verified solution, capture the reusable procedure in the appropriate skill. Keep actual live targets in the project runbook. Verify discovery in a fresh chat and update the task guide if navigation or the applicable skill changes.
- Split independent work only when authorized, give each worker a limited scope and separate files, and verify the combined result in the coordinating chat. Use scripts for long-running work and check their actual status or logs when a result is needed.
- Treat a question as a request for an answer. Follow the user's explicit directions to start, pause, stop or redirect work. Confirm risky work outside the approved scope, and check actual evidence before reporting a result.
