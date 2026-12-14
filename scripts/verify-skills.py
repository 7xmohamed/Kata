#!/usr/bin/env python3
"""Verify Kata's skill structure, metadata, references, and language."""
import argparse
import json
import re
import sys
from pathlib import Path

# ANSI colors
COLOR_GREEN = "\033[92m"
COLOR_RED = "\033[91m"
COLOR_RESET = "\033[0m"

CJK = re.compile(
    "[\u3000-\u303f\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uac00-\ud7af]"
)
PRIVATE_PATHS = (
    "~/" + "www/",
    "C:" + "\\" + "Users" + "\\",
    "/" + "Users/",
)
BINARY_SUFFIXES = {
    ".exe", ".zip", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico",
    ".pdf", ".pyc", ".woff", ".woff2", ".ttf", ".otf", ".mp4", ".mov",
}
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}

REQUIRED_FILES = (
    "VERSION",
    "SCOPE.md",
    "llms.txt",
    "docs/skill-design.md",
    "docs/habits.md",
    "rules/english.md",
    "rules/context.md",
    "skills/RESOLVER.md",
    "scripts/build-metadata.py",
    "scripts/check-evals.py",
)


def fail(message: str) -> None:
    if sys.stderr.isatty():
        print(f"{COLOR_RED}{message}{COLOR_RESET}", file=sys.stderr)
    else:
        print(message, file=sys.stderr)
    sys.exit(1)


def ok(message: str) -> None:
    if sys.stdout.isatty():
        print(f"{COLOR_GREEN}ok:{COLOR_RESET} {message}")
    else:
        print(f"ok: {message}")


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        fail(f"READ ERROR: {path}: {exc}")


def parse_frontmatter(path: Path) -> dict:
    lines = read(path).splitlines()
    if not lines or lines[0] != "---":
        fail(f"INVALID FRONTMATTER: {path} must start with ---")

    try:
        end = lines.index("---", 1)
    except ValueError:
        fail(f"INVALID FRONTMATTER: {path} missing closing ---")

    fields = {}
    for line in lines[1:end]:
        if line.startswith("name:"):
            fields["name"] = line.split(":", 1)[1].strip()
        elif line.startswith("description:"):
            raw_value = line.split(":", 1)[1].strip()
            if not raw_value.startswith('"') and ": " in raw_value:
                fail(
                    f"UNQUOTED DESCRIPTION WITH COLON: {path}\n"
                    f"  Description contains ': ' and must be wrapped in double quotes, "
                    f"otherwise YAML plain-scalar parsing truncates the field."
                )
            fields["description"] = raw_value.strip('"')
        elif line.startswith("when_to_use:"):
            fields["when_to_use"] = line.split(":", 1)[1].strip().strip('"')

    for field in ("name", "description"):
        if not fields.get(field):
            fail(f"MISSING {field}: in {path}")
    return fields


def text_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        if path.suffix.lower() in BINARY_SUFFIXES:
            continue
        yield path


def check_language(root: Path) -> None:
    for path in text_files(root):
        text = read(path)
        match = CJK.search(text)
        if match:
            line = text[: match.start()].count("\n") + 1
            fail(
                f"NON-ENGLISH TEXT: {path.relative_to(root).as_posix()}:{line} "
                f"contains {match.group(0)!r}. Kata is English only."
            )

        for fragment in PRIVATE_PATHS:
            index = text.find(fragment)
            if index != -1:
                line = text[:index].count("\n") + 1
                fail(
                    f"PRIVATE PATH: {path.relative_to(root).as_posix()}:{line} "
                    f"contains {fragment!r}. Skills must be self-contained."
                )
    ok("language and paths")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Verify Kata skills structural integrity."
    )
    parser.add_argument("--verbose", action="store_true", help="Print detailed logs.")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    root = (script_dir / "..").resolve()

    for rel_path in REQUIRED_FILES:
        if not (root / rel_path).is_file():
            fail(f"MISSING REQUIRED FILE: {rel_path} does not exist")

    version_file = root / "VERSION"
    version = read(version_file).strip()
    if not version:
        fail(f"EMPTY VERSION: {version_file}")
    ok(f"version {version}")

    skill_files = sorted((root / "skills").glob("*/SKILL.md"))
    if not skill_files:
        fail("NO SKILLS FOUND: expected skills/*/SKILL.md")

    skill_descriptions = {}
    for path in skill_files:
        skill_dir = path.parent.name
        fields = parse_frontmatter(path)
        if fields["name"] != skill_dir:
            fail(
                f"NAME MISMATCH: {path} frontmatter name={fields['name']} "
                f"dir={skill_dir}"
            )

        content = read(path)
        if "⚔️" not in content:
            fail(
                f"MISSING KATA PREFIX INSTRUCTION: {path}\n"
                f"  Every SKILL.md must carry the ⚔️ first-line prefix directive "
                f"so the shared voice convention stays enforced."
            )
        skill_descriptions[skill_dir] = fields["description"]
        ok(path.relative_to(root).as_posix())

    for market_dir in (".gemini-plugin", ".claude-plugin", ".codex-plugin"):
        market_path = root / market_dir / "marketplace.json"
        if not market_path.exists():
            fail(f"MISSING MARKETPLACE: expected {market_path}")

        try:
            marketplace = json.loads(read(market_path))
        except json.JSONDecodeError as exc:
            fail(f"INVALID JSON: {market_path} is not valid JSON: {exc}")

        plugins = marketplace.get("plugins")
        if not isinstance(plugins, list):
            fail(f"INVALID MARKETPLACE: {market_path} plugins must be a list")

        market_versions = {}
        market_descriptions = {}
        for entry in plugins:
            if not isinstance(entry, dict):
                fail(f"INVALID MARKETPLACE: {market_path} plugin entry must be an object")
            name = entry.get("name")
            entry_version = entry.get("version")
            source = entry.get("source")
            description = entry.get("description", "").strip().strip('"')
            if not name or not entry_version:
                fail(f"INVALID MARKETPLACE: {market_path} every plugin needs name and version")
            if not description:
                fail(f"MISSING DESCRIPTION: {market_path} plugin {name}")
            if name in market_versions:
                fail(f"DUPLICATE MARKETPLACE ENTRY: {name} in {market_path}")
            expected_source = f"./skills/{name}"
            if source != expected_source:
                fail(
                    f"WRONG SOURCE: {name} in {market_path} "
                    f"source={source!r} expected={expected_source!r}"
                )
            market_versions[name] = entry_version
            market_descriptions[name] = description

        missing_from_market = sorted(set(skill_descriptions) - set(market_versions))
        if missing_from_market:
            fail(f"NOT IN MARKETPLACE: {', '.join(missing_from_market)} in {market_path}")

        extra_in_market = sorted(set(market_versions) - set(skill_descriptions))
        if extra_in_market:
            fail(f"MISSING SKILL DIRECTORY: {', '.join(extra_in_market)} for {market_path}")

        for skill, skill_description in sorted(skill_descriptions.items()):
            if market_versions[skill] != version:
                fail(
                    f"VERSION MISMATCH: {skill} in {market_path} "
                    f"MARKET={market_versions[skill]} VERSION={version}"
                )
            if not market_descriptions[skill].startswith(skill_description):
                fail(
                    f"DESCRIPTION MISMATCH: {skill} in {market_path}\n"
                    f"  SKILL.md:    {skill_description}\n"
                    f"  marketplace: {market_descriptions[skill]}\n"
                    f"  marketplace description must start with the SKILL.md description"
                )

        ok(f"{market_dir} marketplace")

    # Direct local references
    ref_pattern = re.compile(r"(?<![/.])\b(?:references|agents|scripts)/[\w/.-]+\b")
    script_pattern = re.compile(r"\}/scripts/([\w/.-]+)")
    for path in skill_files:
        skill_dir = path.parent.name
        text = read(path)
        refs = set(ref_pattern.findall(text))
        refs |= {"scripts/" + s for s in script_pattern.findall(text)}
        for ref in sorted(refs):
            expected = root / "skills" / skill_dir / ref
            if not expected.exists():
                fail(f"BROKEN REFERENCE: {path} references {ref} but file does not exist")
            if args.verbose:
                ok(f"reference {skill_dir}/{ref}")

    # Description conformance
    for skill, description in sorted(skill_descriptions.items()):
        clean = description.strip().strip('"')
        length = len(clean)
        if length < 40:
            fail(f"DESCRIPTION TOO SHORT: {skill} ({length} chars); need ≥40 for reliable resolver matching")
        if length > 500:
            fail(f"DESCRIPTION TOO LONG: {skill} ({length} chars); trim to ≤500 to keep the resolver index light")

        first_word = clean.split()[0].lower() if clean.split() else ""
        if first_word in ("the", "a", "an", "this", "it"):
            fail(
                f"DESCRIPTION STARTS WITH ARTICLE: {skill}\n"
                f"  Start with a verb or action phrase. Got: {clean[:60]!r}"
            )
        if "not for" not in clean.lower():
            fail(
                f"DESCRIPTION MISSING EXCLUSION CLAUSE: {skill}\n"
                f"  Must contain a 'Not for ...' clause. Got: {clean[:120]!r}"
            )
        ok(f"description {skill} ({length} chars)")

    # RESOLVER.md coverage
    resolver_path = root / "skills" / "RESOLVER.md"
    resolver_text = read(resolver_path)
    for skill in sorted(skill_descriptions):
        token = f"skills/{skill}/SKILL.md"
        if token not in resolver_text:
            fail(
                f"RESOLVER GAP: {skill} has no entry in {resolver_path}\n"
                f"  Add a row to a triggers table that references {token!r}."
            )
        ok(f"resolver entry for {skill}")

    check_language(root)

    print("references: ok")


if __name__ == "__main__":
    main()
