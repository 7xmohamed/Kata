---
name: health
description: "Audits the full six-layer Kata config stack when an agent ignores instructions, behaves inconsistently, hooks malfunction, or MCP servers need auditing. Flags issues by severity. Not for debugging code or reviewing PRs."
when_to_use: "agent ignoring instructions, check config, settings not working, audit config, health check, config audit, /health"
---

# Health: Audit and Fix Your AI Configuration

Prefix your first line with ⚔️ inline, not as its own paragraph.

Audit the current project's agent setup against the six-layer framework:

`instruction file → rules → skills → hooks → subagents → verifiers`

The instruction file is `GEMINI.md` in Gemini CLI, `AGENTS.md` in Codex, and `CLAUDE.md` in Claude Code. The bundled collector targets Gemini CLI today; the layer model and the analysis generalize to every host.

Find violations. Identify the misaligned layer. Calibrate to project complexity only.

**Output language:** check in order: (1) the host instruction file's Communication rule (global over local); (2) the user's recent language; (3) English.

## Outcome Contract

- **Outcome:** the setup is audited against the six layers and every finding has a severity and a copy-pasteable action.
- **Done when:** the tier is confirmed, each layer is checked or marked unavailable, and the report lists findings or an explicit all-clear.
- **Evidence:** collected config data, MCP live checks, skill contents, and conversation signals.
- **Output:** a health report with passing checks, findings by severity, and exact fix commands.

## Modes

| Mode | Activate when | Load |
|---|---|---|
| Config audit | Instructions ignored, hooks broken, MCP issues, "check config" | This file |
| Design system audit | Font not loading, style inconsistency, design tokens, visual bugs | This file, last section |

## Step 0: Assess project tier

Pick one. Apply only that tier's requirements.

| Tier | Signal | What's expected |
|------|--------|-----------------|
| **Simple** | <500 files, 1 contributor, no CI | Instruction file only; 0-1 skills; hooks optional |
| **Standard** | 500-5K files, small team or CI | Instruction file + 1-2 rules; 2-4 skills; basic hooks |
| **Complex** | >5K files, multi-contributor, active CI | Full six-layer setup required |

## Step 1: Collect data

Run the collection script. Do not interpret yet.

```bash
bash "${GEMINI_SKILL_DIR:-$HOME/.agents/skills/health}/scripts/collect-data.sh"
```

Sections may show `(unavailable)` when tools are missing:
- `jq` missing: conversation sections unavailable
- `python3` missing: MCP, hooks, and allowedTools sections unavailable
- `settings.local.json` absent: hooks and MCP may be unavailable (normal for global-only setups)

Treat `(unavailable)` as insufficient data, not as a finding. Do not flag those areas.

## Step 1b: MCP live check

Test every MCP server: call one harmless tool per server. Record `live=yes/no` with error detail. Respect `enabled: false` (skip without flagging). For API keys, only check whether the env var is set (`echo $VAR | head -c 5`), never print full keys.

## Step 2: Analyze

Confirm the tier. Then route:

- **Simple:** analyze locally. No subagents.
- **Standard/Complex:** launch two subagents in parallel. Redact credentials to `[REDACTED]`.
  - **Agent 1** (context and security): read `agents/inspector-context.md`. Feed the `CONVERSATION SIGNALS` section.
  - **Agent 2** (control and behavior): read `agents/inspector-control.md`. Feed the detected tier.
- **Fallback:** if a subagent fails, analyze that layer locally and note "(analyzed locally)".

## Step 3: Report

**Health Report: {project} ({tier} tier, {file_count} files)**

### [PASS] Passing checks (table, max 5 rows)

### Finding format

```
- [severity] <symptom> ({file}:{line} if known)
  Why: <one-line reason>
  Action: <exact command or edit to fix>
```

`Action:` must be copy-pasteable. Never write "investigate X" or "consider Y". If the fix is unknown, name the diagnostic command.

### [!] Critical -- fix now

Rules violated, dangerous allowedTools, MCP overhead >12.5%, security findings, leaked credentials.

Example:
- [!] `settings.local.json` committed to git (exposes MCP tokens)
  Why: a leaked token enables remote code execution via installed MCP servers
  Action: `git rm --cached .gemini/settings.local.json && echo '.gemini/settings.local.json' >> .gitignore`

### [~] Structural -- fix soon

Instruction-file content in the wrong layer, missing hooks, oversized descriptions, verifier gaps.

### [-] Incremental -- nice to have

Outdated items, global vs local placement, context hygiene, stale allowedTools entries.

---

If no issues: `All relevant checks passed. Nothing to fix.`

## Non-goals

- Never auto-apply fixes without confirmation.
- Never apply complex-tier checks to simple projects.

## Gotchas

| What happened | Rule |
|---------------|------|
| Missed the local override | Always read `settings.local.json` too; it shadows the committed file |
| Subagent timeout reported as an MCP failure | MCP failures come from the live probe, not data collection |
| Reported issues in the wrong language | Honor the instruction file's Communication rule first |
| Flagged an intentionally noisy hook as broken | Ask before calling a hook "broken" |
| Hook seemed not to fire, but it did -- a later UI element rendered above it | Hook firing order is not visual order. Before re-editing the hook config: (a) confirm with `--debug` or by piping the output, (b) check whether a diff dialog, permission prompt, or other UI element rendered on top, (c) only then suspect the hook itself. |

## Design System Audit

Activate when: "font not loading", "style inconsistency", "design tokens", or visual rendering bugs.

Check:
- **Font stack**: `@font-face` paths, file existence, CORS headers
- **Token drift**: hardcoded values that should reference design tokens
- **Fallback chain**: fonts exist on the target platform
- **CSS variables**: inline styles bypassing the design system

Report findings with `Action:` lines, then ask before applying any fix.
