# Kata Skill Resolver

Routing table from triggers to skills. The agent matches automatically through each SKILL.md `description`. This file is the human-readable index and the source of truth for `verify-skills.py`. Update it when a skill's scope changes.

> **Read the skill file before acting.** When two skills could both match, read both. They are designed to chain: `/think` -> implement -> `/check`.

## By Workflow Phase

### Pre-build

| Trigger | Skill |
|---------|-------|
| New feature / architecture decision / "how should I design this" / "should I build this" / "is it worth it" | `skills/think/SKILL.md` |
| UI / component / page / visual interface / frontend | `skills/design/SKILL.md` |
| Screenshot with a visual complaint | `skills/design/references/mode-screenshot-iteration.md` |
| Print, PDF, resume, white paper layout | `skills/design/references/mode-print-typography.md` |
| System-wide design / data flow / scaling / multi-service | `skills/think/SKILL.md` (Document Architecture Mode) |
| White paper or long document outline | `skills/think/references/mode-document-architecture.md` |
| Keep or remove an existing thing / "is this worth it" | `skills/think/references/mode-evaluation.md` |

### Post-build

| Trigger | Skill |
|---------|-------|
| Done implementing / before merging / "review this" / "look at this code" | `skills/check/SKILL.md` |
| Review issue / review PR / triage / "check if there are issues" | `skills/check/references/mode-triage.md` |
| Security audit / vulnerability check / threat model | `skills/check/SKILL.md` (Specialist Review) |
| Architecture compliance / design-to-code validation | `skills/check/SKILL.md` (Specialist Review) |
| Document review / PDF / release notes | `skills/check/references/mode-document-review.md` |

### Diagnostic

| Trigger | Skill |
|---------|-------|
| Error / crash / test failing / unexpected behavior / "why is this not working" | `skills/hunt/SKILL.md` |
| Regression / broke after update / "used to work" | `skills/hunt/references/mode-bisect.md` |
| PDF looks wrong / page break issue / font not rendering | `skills/hunt/references/mode-rendering-bug.md` |
| Agent ignoring instructions / hook not firing / MCP issue / config audit | `skills/health/SKILL.md` |

### Content

| Trigger | Skill |
|---------|-------|
| Message contains an http(s) URL / any web link / PDF path / "read this" / "summarize this" | `skills/read/SKILL.md` |
| Writing / editing / polishing / "make this sound better" / "remove AI tone" | `skills/write/SKILL.md` |
| Deep research on an unfamiliar domain / six-phase research to draft / synthesizing sources into an article | `skills/learn/SKILL.md` |
| Codify design rules / write a spec / document patterns | `skills/learn/SKILL.md` (Specification Writing Mode) |

## Disambiguation

When multiple skills could match, apply these rules in order:

1. **Most specific wins**: `/design` is more specific than `/think` (UI decisions only). If the user says "design a login page", use `/design`.
2. **Architecture vs feature**: if the request affects multiple services or global data flow, use `/think` (Document Architecture Mode). If it is a single feature, use `/think` (Lightweight or Full).
3. **Security vs review**: if the focus is "will this break" or "is it clean", use `/check`. If the focus is "can this be hacked" or "does it leak data", use `/check` (Specialist Review).
4. **URL routes to content type**: a message with a URL goes to `/read` first. If the result is long research material, chain to `/learn`; if it only needs a quick summary, stop at the `/read` output.
5. **Fix vs review**: code delivered or at PR stage goes to `/check`; code that does not run or behaves wrong goes to `/hunt`. For "look at this", decide by whether there is a concrete error symptom.
6. **Config vs code error**: agent ignoring instructions, hooks not firing, or MCP broken goes to `/health`; an exception in the user's code goes to `/hunt`.
7. **Long-form output vs polish**: writing from scratch to a finished draft goes to `/learn`; an existing draft to edit goes to `/write`.
8. **Judgment vs debugging**: "should I keep this" with no error goes to `/think` Evaluation Mode; "why doesn't this work" with an error goes to `/hunt`.
9. **Fallback**: when both still seem ambiguous, read both SKILL.md "Not for" clauses. Still ambiguous? Ask the user.

## Chaining

Skill transitions are always manual. There is no auto-chaining. Each skill stops and waits for the next instruction.

- `/think` produces a plan -> the user says "implement it" -> implement -> the user says "/check" -> `/check` reviews
- `/read` fetches multiple URLs -> the user says "/learn" -> `/learn` synthesizes
- `/learn` produces a draft -> the user says "/write" -> `/write` polishes
- `/hunt` finds the root cause -> the user says "fix it" -> fix -> the user says "/check" -> `/check` confirms no side effects
- `/health` finds a config issue -> the user says "fix it" -> fix -> the user says "/health" -> re-run

## Latent vs Deterministic

Kata skills are all fat skills (Markdown carrying judgment). Deterministic constraints live in `scripts/verify-skills.py` and `rules/*.md`. Before adding a capability, ask:

- Needs judgment, adapts to context, or asks follow-up questions? -> skill
- Same input always produces the same output, or just validation or lookup? -> script or rule

Do not encode lint checks as skills. Do not stuff research judgment into a shell script. The full doctrine is in `docs/skill-design.md`.
