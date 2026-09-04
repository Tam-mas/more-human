#!/usr/bin/env python3
"""Validate the More Human skill package without external dependencies."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")


def fail(message: str) -> None:
    raise SystemExit(message)


required = {
    "SKILL.md",
    "README.md",
    "AGENTS.md",
    "DESIGN.md",
    "LICENSE",
    "NOTICE.md",
    "agents/openai.yaml",
    "references/rewrite-guide.md",
    "references/voice-matching.md",
    "references/quality-checks.md",
    "scripts/profile_prose.py",
    "scripts/validate-package.py",
}
missing = sorted(path for path in required if not (ROOT / path).is_file())
if missing:
    fail("Missing package files: " + ", ".join(missing))

frontmatter = re.match(r"\A---\n(.*?)\n---\n", SKILL, re.DOTALL)
if not frontmatter:
    fail("SKILL.md must start with YAML frontmatter")

metadata = frontmatter.group(1)
if not re.search(r"(?m)^name: more-human$", metadata):
    fail("SKILL.md must use the name more-human")
version_match = re.search(r'(?m)^\s+version:\s*["\']([^"\']+)["\']\s*$', metadata)
if not version_match:
    fail("SKILL.md must define metadata.version")
if version_match.group(1) not in README:
    fail("README.md must mention the current version")
if "[TODO:" in SKILL:
    fail("Remove TODO placeholders from SKILL.md")
if "## Handle dashes and decorative symbols" not in SKILL:
    fail("SKILL.md must define its typography policy")

linked_references = set(re.findall(r"\(references/([^)]+\.md)\)", SKILL))
actual_references = {path.name for path in (ROOT / "references").glob("*.md")}
if linked_references != actual_references:
    fail(
        "SKILL.md reference links do not match reference files: "
        f"linked={sorted(linked_references)}, actual={sorted(actual_references)}"
    )

sample = "The system is stable. The system is fast. This longer sentence adds contrast."
result = subprocess.run(
    [sys.executable, str(ROOT / "scripts/profile_prose.py"), "--json"],
    input=sample,
    text=True,
    capture_output=True,
    check=True,
)
report = json.loads(result.stdout)[0]
if report["sentences"] != 3 or report["words"] != 13:
    fail(f"Profiler smoke test returned unexpected counts: {report}")
if report["repeated_two_word_openings"].get("the system") != 2:
    fail(f"Profiler did not find repeated openings: {report}")

print(f"More Human v{version_match.group(1)} is valid")
