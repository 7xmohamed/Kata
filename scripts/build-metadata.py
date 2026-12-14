#!/usr/bin/env python3
"""Generate marketplace manifests and host config copies.

Sources of truth:
  VERSION                    -- release version
  skills/*/SKILL.md          -- skill names and descriptions
  AGENTS.md                  -- canonical project guide

Run `make regenerate` after editing any source. Use `--check` in CI to fail on drift.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_FILE = ROOT / "VERSION"
AGENTS_FILE = ROOT / "AGENTS.md"
SKILLS_DIR = ROOT / "skills"

SKILL_ORDER = ["think", "design", "check", "hunt", "write", "learn", "read", "health"]
HOST_CONFIGS = ("CLAUDE.md", "CODEX.md", "GEMINI.md")
MARKETPLACE_DIRS = (".gemini-plugin", ".claude-plugin", ".codex-plugin")
MARKETPLACE_SCHEMA = "https://google.com/gemini-cli/marketplace.schema.json"
HOMEPAGE = "https://github.com/7xmohamed/Kata"
OWNER = {"name": "7xmohamed", "email": "7xmohamed.dev@gmail.com"}
CATEGORY = "development"


def fail(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(1)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        fail(f"READ ERROR: {path}: {exc}")


def parse_frontmatter(path: Path) -> dict:
    lines = read_text(path).splitlines()
    if not lines or lines[0] != "---":
        fail(f"INVALID FRONTMATTER: {path} must start with ---")
    try:
        end = lines.index("---", 1)
    except ValueError:
        fail(f"INVALID FRONTMATTER: {path} missing closing ---")

    fields = {}
    for line in lines[1:end]:
        for key in ("name", "description"):
            if line.startswith(f"{key}:"):
                fields[key] = line.split(":", 1)[1].strip().strip('"')
    for key in ("name", "description"):
        if not fields.get(key):
            fail(f"MISSING {key}: in {path}")
    return fields


def load_version() -> str:
    version = read_text(VERSION_FILE).strip()
    if not version:
        fail(f"EMPTY VERSION: {VERSION_FILE}")
    return version


def load_skills() -> dict:
    skills = {}
    for skill_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            continue
        fields = parse_frontmatter(skill_file)
        if fields["name"] != skill_dir.name:
            fail(
                f"NAME MISMATCH: {skill_file} frontmatter name={fields['name']} "
                f"dir={skill_dir.name}"
            )
        skills[skill_dir.name] = fields["description"]

    missing = sorted(set(SKILL_ORDER) - set(skills))
    extra = sorted(set(skills) - set(SKILL_ORDER))
    if missing:
        fail(f"MISSING SKILL: {', '.join(missing)}")
    if extra:
        fail(f"UNLISTED SKILL: {', '.join(extra)} -- add it to SKILL_ORDER in scripts/build-metadata.py")
    return skills


def marketplace_content(version: str, skills: dict) -> str:
    manifest = {
        "$schema": MARKETPLACE_SCHEMA,
        "name": "kata",
        "description": "Personal skill collection for Kata: " + ", ".join(SKILL_ORDER) + ".",
        "owner": OWNER,
        "plugins": [
            {
                "name": name,
                "description": skills[name],
                "version": version,
                "category": CATEGORY,
                "source": f"./skills/{name}",
                "homepage": HOMEPAGE,
            }
            for name in SKILL_ORDER
        ],
    }
    return json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"


def expected_files() -> dict:
    version = load_version()
    skills = load_skills()
    agents = read_text(AGENTS_FILE)

    expected = {}
    for host_config in HOST_CONFIGS:
        expected[ROOT / host_config] = agents
    manifest = marketplace_content(version, skills)
    for market_dir in MARKETPLACE_DIRS:
        expected[ROOT / market_dir / "marketplace.json"] = manifest
    return expected


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate marketplace manifests and host config copies."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if any generated file is missing or out of date.",
    )
    args = parser.parse_args()

    expected = expected_files()
    drift = []
    for path, content in expected.items():
        current = path.read_text(encoding="utf-8") if path.is_file() else None
        if current == content:
            continue
        drift.append(path)
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"wrote: {path.relative_to(ROOT).as_posix()}")
        else:
            print(f"DRIFT: {path.relative_to(ROOT).as_posix()}", file=sys.stderr)

    if args.check and drift:
        fail(
            "Generated files are out of date. Run `make regenerate` and commit the result."
        )

    if not drift:
        print("generated files: ok")


if __name__ == "__main__":
    main()
