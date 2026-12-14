# Skill Design

How Kata skills are written. Read this before adding or changing one.

## Give the target, not the path

State the outcome, the constraints that matter, and how the result is verified. Let the model choose the route. A skill that spells out every step buys compliance and loses judgment.

## The outcome contract

Every SKILL.md opens with four lines:

- **Outcome**: what changes for the user.
- **Done when**: the observable condition that ends the task.
- **Evidence**: what the skill reads or runs to know it is done.
- **Output**: the shape of the final answer or artifact.

If you cannot fill these in, the skill is not ready.

## One skeleton

All skills share the same order: frontmatter, the sword line, title and tagline, Outcome Contract, modes, Hard Rules, Gotchas, Output, Next. A reader who knows one skill knows where to look in the others.

Use one name per concept. `Hard Rules` are must-obey constraints. `Hard Stops` is check's separate merge-blocker list. `Gotchas` are past failures, one row each.

## The no-op test

A line earns its place only if it changes behavior. Delete generic encouragement ("be careful", "think deeply") and merge repeated constraints. When unsure, keep it until a real comparison resolves the doubt.

## Modes

A mode is a branch only some runs need. Put the shared spine in SKILL.md and the branch in `references/mode-<name>.md`. A diff review should not pay for the release playbook.

## Catalogs consolidate

Before adding a row, example, or banned phrase, find the existing principle it instantiates and fold it in. A second encoding of the same rule is drift, not coverage.

## Tables over prose

Enumerations, triggers, severity levels, and comparisons belong in tables. Prose is for reasoning that cannot be tabulated.

## Descriptions

The frontmatter `description` says what the skill does, when to use it, and what it is not for. Keep it under 500 characters. Put synonyms and host-specific trigger phrases in `when_to_use`, not in the description.

## Gotchas come from failures

Every row in a Gotchas table traces to a real failure. No hypothetical traps. State what happened and the rule that prevents it.

## Self-contained

A skill may reference files inside its own directory. It may not depend on a machine path, a private file outside the repo, or another installed skill's internals. Use the host's native tools when available, with an inline fallback.

## Skill or script

| Question | Skill | Script or rule |
|---|---|---|
| Does the user need judgment, adaptation, or a follow-up question? | Yes | No |
| Does the same input always produce the same output? | No | Yes |
| Is it a lookup, list, or invariant check? | No | Yes |
| Does behavior shift with conversation context? | Yes | No |

Do not encode lint checks as skills. Do not stuff judgment into a shell script.
