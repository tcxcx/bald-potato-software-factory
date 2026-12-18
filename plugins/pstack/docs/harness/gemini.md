# pstack in Gemini / Antigravity

pstack skills use Cursor names. In Gemini / Antigravity (`agy`), read this file once per session, then map each Cursor name in a skill with the tables below. `<pstack>` means `~/.gemini/config/plugins/pstack`. If a Cursor field has no row, drop it and say so. Never pass a field or value the tool schema rejects.

## Tools

| Cursor | Gemini / Antigravity (`agy`) |
| --- | --- |
| `Task` | `invoke_subagent` (for single or parallel subagents) or `run_workflow` (for multi-stage Python orchestration with `agent`, `parallel`, `pipeline`, and `phase`). |
| `AskQuestion` | `ask_question`. In headless `-p` mode, settle the choice yourself and state the assumption. |
| Open a todolist | Keep a Markdown checklist in your reply (or in a conversation artifact under `<appDataDir>/brain/<conversation-id>/`) and update it at each phase, keeping `skip: <reason>` items verbatim. |
| Run another pstack skill (`/name` or "the **name** skill") | `read_file` `~/.gemini/config/plugins/pstack/skills/<name>/SKILL.md` and follow it. Every pstack skill is also callable by the user via `/<name>` (or `/pstack:<name>`). Prefer pstack skills over generic workspace skills. |
| `Grep`, `Glob` | `grep_search` / `find_by_name` when available, or `run_command` with `rg` / `fd`. |

## Subagent fields

| Cursor | Gemini / Antigravity (`agy`) |
| --- | --- |
| `subagent_type: generalPurpose` | `TypeName: "self"` |
| `poteto-agent`, `comment-sicko` | `TypeName: "poteto-agent"`, `TypeName: "comment-sicko"` (or `TypeName: "self"` with `~/.gemini/config/plugins/pstack/agents/<name>.md` read first if custom agent types are restricted). |
| `readonly: true` | `TypeName: "research"` (runs in a read-only sandbox) or `TypeName: "self"` with `"Do not edit files"` in `Prompt` when MCP or network access is needed, checking `git status` afterward. |
| `readonly: false` | `TypeName: "self"` or `TypeName: "poteto-agent"`. Keeps write tools and MCP servers. |
| `environment: "cloud"` | `Workspace: "share"` (creates a git-worktree-style shared workspace for independent branching without duplicating storage) or `Workspace: "branch"` (isolated clone). Name the branch or commit in `Prompt`. |
| `environment: "local"` | `Workspace: "inherit"` (or omit `Workspace`). |
| `cloud_base_branch: <b>` | Set `Workspace: "share"` (or `"branch"`) and instruct the worker in `Prompt` to check out `<b>` first. |
| `run_in_background: true` | Omit. `invoke_subagent` runs in the background by default and wakes you when it completes. Never poll in a loop. |
| `resume` | Call `send_message(Recipient="<conversationId>", Message="...")` to continue an existing subagent's work, or invoke a fresh subagent with consolidated scope per `poteto-mode`. |
| `file_attachments` | List the absolute paths in `Prompt`. |

## Models

| Cursor | Gemini / Antigravity (`agy`) |
| --- | --- |
| `claude-<family>-<version>-<effort>[-fast]`, such as `claude-opus-5-5-xhigh` | `Model: "inherit"` (uses your active session model, e.g. `gemini-4-neon-xhigh` or `gemini-4-neon-high`) or `Model: "pro"`. |
| A `grok-*`, `gpt-*`, or `composer-*` slug, such as `grok-4.7-xhigh-fast` | `Model: "inherit"` (default) or `Model: "flash"` (`gemini-3.8-flash-high`) for high-fan-out explorers, swarm workers, or fast code delegates when configured in `~/.gemini/config/pstack-models.md`. |
| `auto` or `inherit-parent` | `Model: "inherit"` (or omit `Model`). |
| The `pstack-models.mdc` rule, `~/.cursor/rules/pstack-models.mdc` | `~/.gemini/config/pstack-models.md` (and the inline defaults in `~/.gemini/config/plugins/pstack/rules/AGENTS.md`). Read `~/.gemini/config/pstack-models.md` when present; otherwise use the Gemini defaults (`inherit` / `pro` for judgment & hardest tasks, `inherit` / `flash` for explorers & swarm workers). |
| Diverse multi-model panels (`arena`, `architect`, `interrogate`) | In Gemini, spawn the panel seats with `Model: "inherit"` (or pair `"pro"` and `"flash"`) and differentiate seats by explicit architectural/adversarial angle so every seat brings independent signal. |

## setup-pstack

In Gemini / Antigravity, `setup-pstack` writes `~/.gemini/config/pstack-models.md`:

- **Detect**: Run `agy models` to list available CLI models (`gemini-4-neon-xhigh`, `gemini-4-neon-high`, `gemini-4-neon-medium`, `gemini-4-neon-low`, `gemini-4-argon-high`, `gemini-3.8-flash-high`, `gemini-3.1-pro-high`, etc.) and map subagent `Model` tiers (`inherit`, `pro`, `flash`, `flash_lite`).
- **Defaults**: Judgment, prose, hardest tasks, explainers, synthesizers -> `inherit` (`gemini-4-neon-xhigh` / `gemini-4-neon-high`); code delegates -> `inherit` (`gemini-4-neon-xhigh` / `gemini-4-neon-high`); high-fan-out explorers and swarm workers -> `inherit` or `flash` (`gemini-3.8-flash-high`).
- **Write**: Write `~/.gemini/config/pstack-models.md` with the `# budget` line and one line per role.

## Paths

| Cursor | Gemini / Antigravity (`agy`) |
| --- | --- |
| `.cursor/skills/`, `~/.cursor/skills/` | `.agents/skills/`, `~/.gemini/config/skills/` |
| `~/.cursor/plugins/`, `.cursor-plugin/plugin.json` | `~/.gemini/config/plugins/pstack/`, `plugin.json` |
| `.cursor/rules/*.mdc`, always-applied rules | `~/.gemini/config/plugins/pstack/rules/AGENTS.md`, `GEMINI.md`, `AGENTS.md`, or `.agents/rules/*.md` |
| `https://github.com/cursor/plugins/blob/main/pstack/<path>` | `~/.gemini/config/plugins/pstack/<path>` locally. Read the local copy and never fetch it. |
| Transcripts in `~/.cursor/projects/<slug>/agent-transcripts/` | `~/.gemini/antigravity-cli/brain/<conversation-id>/.system_generated/logs/transcript.jsonl` (and `transcript_full.jsonl`). |

## Cursor-only features

Gemini / Antigravity has no Cursor Automations, Bugbot, Cursor cloud agents dashboard, or built-in PR tool. When a step needs one, put one line in your reply, `Skipped in Gemini: <step>. <reason>.`, then go on to the next step. Do not stop, ask, or retry.

| Cursor | Gemini / Antigravity (`agy`) |
| --- | --- |
| Cursor Automations: routines, `update_state` routine calls, `api2.cursor.sh/automations` webhooks | Skip with the line. |
| Bugbot | Bugbot comments on a GitHub PR are ordinary review threads; triage them with `gh`. Skip a step that starts, waits for, or configures Bugbot when the PR has no Bugbot check or comment. |
| Cursor cloud agents | `environment: "cloud"` maps to `Workspace: "share"` or `"branch"` on `invoke_subagent`. Skip a step that needs the Cursor cloud dashboard itself. |
| A built-in PR tool | Use `gh pr create` / `gh`. That is not a skip, so write no line. |
