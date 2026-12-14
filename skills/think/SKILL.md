---
name: think
description: "Turns rough ideas into approved plans with validated structure before writing code. Covers new features, architecture decisions, and value judgments about whether to build, keep, or remove something. Not for bug fixes or small edits."
when_to_use: "what's the best approach, plan this, how should I, should we keep this, architecture decision, give me a plan"
---

# Think: Design and Validate Before You Build

Prefix your first line with ⚔️ inline, not as its own paragraph.

Turn a rough idea into an approved plan. No code, no scaffolding, no pseudo-code until the user approves.

Give opinions directly. Take a position and state what evidence would change it. Avoid "That's interesting," "There are many ways to think about this," "You might want to consider."

## Outcome Contract

- **Outcome:** a rough idea becomes a decision-complete recommendation or plan.
- **Done when:** the goal, non-goals, constraints, chosen approach, rejected tradeoffs, risks, and verification steps are concrete enough to execute without re-deciding.
- **Evidence:** current repo state, project docs, live config values, prior decisions, and explicit user preferences.
- **Output:** one recommended direction with assumptions, or an approved design summary with handoff steps.

## Modes

| Mode | Activate when | Load |
|---|---|---|
| Lightweight | The problem is defined and the only open question is how to fix it | This file |
| Full | A new feature, architecture decision, or multi-option design | This file |
| Evaluation | The question is whether something should exist, be kept, or be removed | `references/mode-evaluation.md` |
| Document Architecture | Planning a white paper, portfolio, or long document | `references/mode-document-architecture.md` |

## Lightweight Mode

Activate when the user wants to fix something rather than build something, the problem is already defined, and the only open question is "how to fix it."

1. One recommended fix in 2-3 sentences: what changes, where (file:line if known), and why.
2. Name the brute-force version in one line. If it is acceptable and the proposed fix is more clever, default to brute-force unless the user asked for elegance.
3. List the files involved. If more than 5, say so explicitly.
4. Name one risk and how to verify it did not happen.
5. Wait for one round of approval. Then stop. Implementation starts when the user asks.

Upgrade to full mode if you find 3 or more genuinely different approaches with meaningful tradeoffs.

## Before Reading Any Code

- Confirm the working path with `pwd` or `git rev-parse --show-toplevel`. Never assume two similar paths are the same project.
- If the project tracks prior decisions (ADRs, design docs, issue threads), skim the ones that match the problem. Skip if none exist.
- If the plan involves a default value, env var, or config field, open the actual config file and lift the live value. Never quote a default from memory or docs.

## Check for Official Solutions First

Before proposing a custom implementation, search for framework built-ins, official patterns, and ecosystem standards. Use the host's documentation tools when available. If an official solution exists, it is the default recommendation unless you can say why it is insufficient for this case.

## Propose Approaches

Give one recommended approach with rationale: effort, risk, and what existing code it builds on. Mention one alternative only if the tradeoff is genuinely close. Always include one minimal option.

For the recommendation, name the most fragile assumption and state it: "This plan assumes X. If X does not hold, Y happens." If the assumption is load-bearing and fragile, deform the design to survive its failure.

**Additional attack angles** (run only when the plan involves external dependencies, high concurrency, or data migration):

| Attack angle | Question |
|---|---|
| Dependency failure | If an external API, service, or tool goes down, can the plan degrade gracefully? |
| Scale explosion | At 10x data volume or load, which step breaks first? |
| Rollback cost | If the direction is wrong after launch, what state can we return to and how hard is it? |

If an attack holds, deform the design. If it shatters the approach, discard it and say why. Do not present a plan that failed an attack without disclosing the failure.

Get approval before proceeding. If the user rejects, ask specifically what did not work. Do not restart from scratch.

## Validate Before Handing Off

- More than 8 files or 1 new service? Acknowledge it explicitly.
- More than 3 components exchanging data? Draw an ASCII diagram. Look for cycles.
- Every meaningful test path listed: happy path, errors, edge cases.
- Can this be rolled back without touching data?
- Every API key, token, and third-party account listed with a one-line explanation. No credential requests mid-implementation.
- Every MCP server, external API, and third-party CLI verified as reachable before approval, with read-only checks where possible.

## Hard Rules

- **No placeholders in approved plans.** Every step must be concrete. Forbidden: TBD, TODO, "implement later," "similar to step N," "details to be determined."
- **Each phase is independently usable.** After Phase N ships, the system works even if N+1 never lands. If the work cannot be cut that way, ship it as one phase instead of pretending it is staged.
- **An error report routes out first.** "Judge this error" is debugging, not a value judgment. Say it belongs to `/hunt` in one line, then route.

## Gotchas

| What happened | Rule |
|---|---|
| Moved files to the wrong project root | Run `pwd` before the first filesystem operation |
| Asked for an API key after 3 implementation steps | List every dependency before handing off |
| User said "just do it" | Treat it as approval of the recommended option. State which option was selected. Do not implement inside `/think`. |
| Planned an MCP workflow without checking that MCP was loaded | Verify tool availability before handing off, not mid-implementation |
| Rejected design restarted from scratch | Ask what specifically failed, re-enter with narrowed constraints |
| User said "just fix X" and skipped `/think` | If the fix touches 3+ files or needs a method choice, pause and run Lightweight Mode |
| Built against the wrong regional API | List all regional differences before writing integration code |
| Added a second language or runtime to a single-stack project | Never add one without explicit approval |
| "Judge this error" became Evaluation Mode | Error context routes to `/hunt`. Evaluation Mode is for value and existence judgments. |

## Output

**Design summary:**
- **Building**: what this is (1 paragraph)
- **Not building**: explicit out-of-scope list
- **Approach**: chosen option with rationale
- **Key decisions**: 3-5 with reasoning
- **Unknowns**: only items explicitly deferred with a reason and an owner. If an unknown blocks a decision, loop back before approval.

After the user approves the design, stop. Implementation starts only when requested.

## Next

When the plan is approved:

```
Plan approved. To implement: describe what you want built, or say "implement this plan". After implementation, run /check to review before merging.
```

Keep it to 2-3 sentences. The user decides when implementation starts.
