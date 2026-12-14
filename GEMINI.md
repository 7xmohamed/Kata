# Kata 2.0 ⚔️

Personal skill collection for AI agents. Eight skills covering the engineering workflow: think, design, check, hunt, write, learn, read, health.

## Structure

```text
VERSION                  -- single source of truth for the release version
SCOPE.md                 -- what belongs in Kata and what does not
llms.txt                 -- machine-readable index for agents
docs/
  habits.md              -- the eight habits across the lifecycle
  skill-design.md        -- how skills are written
rules/
  anti-patterns.md       -- cross-skill AI failure modes
  context.md             -- memory and prior-decision discipline
  english.md             -- English coaching rule
skills/
  RESOLVER.md            -- trigger to skill routing table
  check/                 -- review before merging
    agents/              -- reviewer-security.md, reviewer-architecture.md
    references/          -- persona-catalog.md, mode-triage.md, mode-document-review.md
    scripts/             -- run-tests.sh
  design/                -- production-grade frontend UI
    references/          -- design-reference.md, mode-*.md
  health/                -- AI agent config audit
    agents/              -- inspector-context.md, inspector-control.md
    scripts/             -- collect-data.sh
  hunt/                  -- systematic debugging
    references/          -- mode-bisect.md, mode-rendering-bug.md
  learn/                 -- research to published output
  read/                  -- fetch a URL or PDF as Markdown
    references/          -- read-methods.md
    scripts/             -- fetch.sh
  think/                 -- design and validate before building
    references/          -- mode-evaluation.md, mode-document-architecture.md
  write/                 -- natural prose in English
    references/          -- write-en.md
evals/                   -- behavior cases with accept/reject rubrics
scripts/
  build-metadata.py      -- generate marketplaces and host config copies
  check-evals.py         -- validate the eval cases
  verify-skills.py       -- structural and language checks
  run-smoke-tests.py     -- script smoke tests
  statusline.sh          -- the statusline itself
  setup-statusline.sh    -- install the statusline into ~/.gemini/
.gemini-plugin/          -- generated marketplace registry
.claude-plugin/          -- generated marketplace registry
.codex-plugin/           -- generated marketplace registry
AGENTS.md                -- canonical project guide
CLAUDE.md                -- generated copy of AGENTS.md
CODEX.md                 -- generated copy of AGENTS.md
GEMINI.md                -- generated copy of AGENTS.md
```

Each skill has a `SKILL.md` loaded on demand by the active agent. Supporting content lives in subdirectories. `skills/RESOLVER.md` is the human-readable index of which trigger maps to which skill; keep it in sync when a skill's scope changes.

## Skill vs Script: Latent vs Deterministic

Before adding a capability, decide which layer it belongs in. Kata's eight skills are all **fat skills** (Markdown carrying judgment). Anything that is pure verification, lookup, or table-driven enforcement belongs in `scripts/` or `rules/`, not in a SKILL.md.

| Question | YES → | NO → |
|----------|-------|------|
| Does the user need the model to think, adapt, or ask? | **Skill** | Script / rule |
| Does the same input always produce the same output? | **Script / rule** | Skill |
| Does it depend on the user's project environment? | **Skill** | Script / rule |
| Is it a lookup, list, or status check? | **Script / rule** | Probably skill |
| Does behavior shift with conversation context? | **Skill** | Script / rule |

Examples in this repo:
- `verify-skills.py` = script (frontmatter, references, language, routing, all deterministic)
- `rules/english.md` = rule (applies in every session, no judgment needed)
- `/think`, `/hunt`, `/check` = skills (each reads the situation and decides)
- `/health` diagnostics = skill (tier-aware, context-sensitive)

Rule of thumb: if you catch yourself writing "if X then Y" enumeration inside a SKILL.md, it probably wants to be a script. If you catch yourself writing "the agent should use good judgment" inside a shell script, that part wants to be a skill. The full doctrine is in `docs/skill-design.md`.

## Generated Files

`VERSION` and each `skills/*/SKILL.md` frontmatter are the source of truth. Do not hand-edit the three marketplace files or `CLAUDE.md` / `CODEX.md` / `GEMINI.md`.

```bash
make regenerate          # rewrite generated files
make verify-generated    # fail if anything drifted
```

## Verification

Run `make test` before any commit. It checks the skill structure, generated files, eval cases, and script smoke tests. If the diff is non-trivial, also run `/check`.

## Commit Convention

`{type}: {description}` -- types: feat, fix, refactor, docs, chore

## Release Convention

- Title: `V{version} {Codename} {emoji}` -- e.g., `V2.0.0 Form ⚔️`
- Tag: `v{version}` (lowercase v)
- Body: Markdown, English only, in this shape:

```markdown
<div align="center">
  <img src="..." width="120" />
  <h1>Kata V{version}</h1>
  <p><em>tagline</em></p>
</div>

### Changelog

1. **SkillName**: One sentence on what changed and its user effect.
2. ...

Update: `npx skills add 7xmohamed/Kata@latest` · ⭐ [7xmohamed/Kata](https://github.com/7xmohamed/Kata)
```

- Each item: `**Label**: one sentence`. The bold label is the skill or module name; the sentence leads with what changed.
- Style: engineer-facing, no marketing language.
- Footer: update command + star + repo link.
