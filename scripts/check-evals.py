#!/usr/bin/env python3
"""Validate the eval cases under evals/.

Each case is a directory with a non-empty prompt.md and an expected.md that
contains Accept and Reject sections. All text must be English only.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVALS_DIR = ROOT / "evals"
CASE_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CJK = re.compile(
    "[\u3000-\u303f\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uac00-\ud7af]"
)


def fail(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(1)


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        fail(f"READ ERROR: {path}: {exc}")


def main() -> None:
    if not EVALS_DIR.is_dir():
        fail(f"MISSING EVALS DIRECTORY: {EVALS_DIR}")

    cases = sorted(p for p in EVALS_DIR.iterdir() if p.is_dir())
    if not cases:
        fail("NO EVAL CASES: expected at least one evals/<case>/ directory")

    for case in cases:
        if not CASE_NAME.match(case.name):
            fail(
                f"INVALID CASE NAME: {case.name} -- use lowercase words joined by hyphens"
            )

        prompt_path = case / "prompt.md"
        expected_path = case / "expected.md"
        for path in (prompt_path, expected_path):
            if not path.is_file():
                fail(f"MISSING EVAL FILE: {path.relative_to(ROOT).as_posix()}")

        prompt = read(prompt_path).strip()
        if len(prompt) < 40:
            fail(
                f"PROMPT TOO SHORT: {prompt_path.relative_to(ROOT).as_posix()} "
                "needs enough context to run on its own"
            )

        expected = read(expected_path)
        for section in ("Accept", "Reject"):
            if not re.search(rf"^#{{1,2}} {section}$", expected, re.MULTILINE):
                fail(
                    f"MISSING {section} SECTION: in {expected_path.relative_to(ROOT).as_posix()}"
                )

        for path in (prompt_path, expected_path):
            match = CJK.search(read(path))
            if match:
                line = read(path)[: match.start()].count("\n") + 1
                fail(
                    f"NON-ENGLISH TEXT: {path.relative_to(ROOT).as_posix()}:{line} "
                    f"contains {match.group(0)!r}"
                )

        print(f"ok: {case.name}")

    print(f"evals: {len(cases)} cases ok")


if __name__ == "__main__":
    main()
