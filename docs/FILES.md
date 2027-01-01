# Inside AgentContinuity

[Setup prompts](../README.md) · [Walkthrough](GUIDE.md) · [Claude Code](CLAUDE-CODE.md) · [Illustrated PDF](AgentContinuity.pdf)

The download contains the instructions and source files. The assistant uses them to create private records elsewhere on your computer. Keep the download separate from the guide it builds.

## Which file does what?

| When | File | Purpose |
| --- | --- | --- |
| Before you begin | [README.md](../README.md) | Choose your assistant and copy the two prompts. |
| First chat | [SETUP.md](../SETUP.md) | Locate an existing guide or build one. Only touch the selected app’s personal instruction file. |
| Before copying | [manifest.json](../kit/manifest.json) | Check file paths and hashes for incomplete or altered files. Obtain the ZIP from the official repository. |
| Codex setup | [Codex starter](../kit/reference/Codex-starter.md) | Add a pointer to the guide in the active personal instruction file. The default is `~/.codex/AGENTS.md`. A nonempty override takes precedence. |
| Claude Code setup | [Claude starter](../kit/reference/Claude-starter.md) | Point the active user `CLAUDE.md` at the guide. The default is `~/.claude/CLAUDE.md`. |
| If using multiple machines | [Profile example](../kit/reference/environment-profile.json) | Illustrates host-specific configuration. Replace placeholders only if needed. This is not an active profile. |
| Optional integrations | [Tool notes](../kit/TOOLS.md) | What to check before choosing a tool. |
| When a project needs records | [Project template](../templates/INDEX.md) | An example the assistant can adapt. You do not fill this out before installation. |

## How a new conversation resumes

The active personal instructions point to a private guide. Its [index](../kit/task-directory/INDEX.md) routes work by topic. A topic links to a real project. Its handoff says what happened, where the evidence is and what to do next. The newly created `SETUP-HANDOFF.md` is specifically for recovering or checking the installation.

| Source file in the guide | When to update it |
| --- | --- |
| [Working method](../kit/task-directory/WORKING-METHOD.md) | When the way you record findings, decisions or approvals changes. |
| [Project map](../kit/task-directory/PROJECTS.md) | When a real project or project index is added. |
| [Environment](../kit/task-directory/CODEX-ENVIRONMENT-REVIEW.md) | When the host, configuration paths or available tools change. The historical filename works for both assistants. |
| [Tool reference](../kit/task-directory/TOKEN_TOOLS.md) | When an optional tool becomes available or its behavior changes. |
| [Shared connections](../kit/task-directory/SERVER-OPERATIONS.md) | When several projects use a service. Record the purpose and protected reference only. |
| [Task catalog](../kit/task-directory/TASK-CATALOG.md) | When an authorized chat is linked. Mark title-only findings unreviewed. |
| [Task-to-document map](../kit/task-directory/TASK-DOCUMENT-MAP.md) | When a conversation and project record are related. |
| [Review log](../kit/task-directory/REVIEW-LOG.md) | When a check passes or a gap is discovered. |
| [Optional references](../kit/task-directory/OPTIONAL-REFERENCES.md) | When private publishing or several machines require special handling. |

## Local search and history

The [builder](../kit/task-directory/build_guide.py) renders the guide locally and indexes its Markdown pages. The [search notes](../kit/task-directory/SEARCH-NOTES.md) describe the output. Edit the private Markdown to maintain the guide. The generated index and search files are local tools, never the source of your instructions.

The [independent work rules](../kit/reference/Independent-work.md) apply only with this user's permission in the selected app. Both starters include priority rules. The shared [working method](../kit/task-directory/WORKING-METHOD.md#active-work-and-commitments) tracks commitments without sharing permissions.

The three starter data files contain no personal records. [Task data](../kit/task-directory/task-document-map.json) begins with an empty task list. [App links](../kit/task-directory/app-task-links.json) and [workflow overrides](../kit/task-directory/workflow-overrides.json) allow curated discovery on compatible Codex installations.

The [optional Codex inventory](../kit/task-directory/inventory_tasks.py) reads local history to find document references. It can regenerate local catalogs. Leave it off unless the user approves that work, the schema matches and curated entries are protected. Claude Code does not need it. Neither setup requires exporting chat transcripts.

## Further reading

[Annotated Codex example](PROFILE.md) explains the longer example from the original article. It illustrates choices for one environment. Its example permissions, paths and maintenance routines do not apply to your installation. The shorter starter files above are used for setup.

For native instruction precedence, see [OpenAI’s Codex guide](https://developers.openai.com/codex/guides/agents-md/) and [Anthropic’s Claude Code guide](https://code.claude.com/docs/en/memory).
