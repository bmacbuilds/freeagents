#!/usr/bin/env python3
"""Builds AI Bio's two other forms from the skill itself, so all three always say the same thing.

    python3 aibio/build.py [OUT]

AI-Bio-instructions.md   the skill as one Markdown file, for ChatGPT, Gemini and any AI app without skills: the
                         activation line, SKILL.md without its front matter, then pages.md in place of the file it names.
OUT/ai-bio.zip           the skill folder, for Claude's Customize, Skills, Upload (a release asset, never committed).
Run it after any change to the skill, and commit AI-Bio-instructions.md. No dependencies.
"""
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE / "skills" / "ai-bio"
ACTIVATE = "Use these AI Bio instructions now. Start with the suggested bio.\n\n"
POINTER = "read `pages.md` in this skill"
INSTEAD = "read “AI Bio pages”, at the end of these instructions"


def instructions() -> str:
    skill = (SKILL / "SKILL.md").read_text()
    parts = skill.split("---\n", 2)
    if len(parts) != 3 or parts[0]:
        raise SystemExit("SKILL.md must open with its front matter")
    body = parts[2].lstrip("\n")
    if body.count(POINTER) != 1:
        raise SystemExit(f"SKILL.md must name pages.md exactly once, as “{POINTER}”")
    body = body.replace(POINTER, INSTEAD)
    return ACTIVATE + body.rstrip("\n") + "\n\n" + (SKILL / "pages.md").read_text()


def zip_to(out: Path) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    path = out / "ai-bio.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(SKILL.iterdir()):
            z.write(f, f"ai-bio/{f.name}")
    return path


if __name__ == "__main__":
    (HERE / "AI-Bio-instructions.md").write_text(instructions())
    print("wrote", HERE / "AI-Bio-instructions.md")
    if len(sys.argv) > 1:
        print("wrote", zip_to(Path(sys.argv[1])))
