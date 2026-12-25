#!/usr/bin/env python3
"""Validate all Agent Skills in skills/ for spec compliance, link integrity, and 70-tip coverage."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

errors = []
warnings = []
covered_tips = set()

skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
if not skill_dirs:
    print("ERROR: No skill directories found in skills/")
    sys.exit(1)

for sdir in skill_dirs:
    skill_md = sdir / "SKILL.md"
    if not skill_md.is_file():
        errors.append(f"{sdir.name}: missing SKILL.md")
        continue

    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > 500:
        errors.append(f"{sdir.name}/SKILL.md: {len(lines)} lines exceeds 500-line limit")

    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{sdir.name}/SKILL.md: missing YAML frontmatter")
        continue

    fm = m.group(1)
    name_m = re.search(r"^name:\s*([^\n]+)", fm, re.M)
    desc_m = re.search(r"^description:\s*(.+)", fm, re.M | re.S)
    if not name_m:
        errors.append(f"{sdir.name}/SKILL.md: missing frontmatter 'name'")
    else:
        name = name_m.group(1).strip().strip("'\"")
        if name != sdir.name:
            errors.append(f"{sdir.name}/SKILL.md: name '{name}' != directory '{sdir.name}'")
        if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
            errors.append(f"{sdir.name}/SKILL.md: invalid name '{name}'")

    if not desc_m:
        errors.append(f"{sdir.name}/SKILL.md: missing frontmatter 'description'")
    else:
        # Collapse YAML folded scalar
        desc_raw = fm.split("description:", 1)[1].strip()
        desc_clean = re.sub(r"^>[-]?\s*", "", desc_raw)
        desc_clean = " ".join(desc_clean.split())
        if not desc_clean:
            errors.append(f"{sdir.name}/SKILL.md: empty description")
        elif len(desc_clean) > 1024:
            errors.append(f"{sdir.name}/SKILL.md: description {len(desc_clean)} chars > 1024")

    # Check relative links inside SKILL.md
    for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        if link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = (sdir / link).resolve()
        if not target.is_file():
            errors.append(f"{sdir.name}/SKILL.md: broken relative link '{link}'")

    # Track tip numbers mentioned in non-navigator skills
    if sdir.name != "google-ai-2026-navigator":
        for tm in re.finditer(r"\bTips?\s+(\d+)(?:\s*(?:–|-|,|&|and)\s*(\d+))?", text):
            covered_tips.add(int(tm.group(1)))
            if tm.group(2):
                a, b = int(tm.group(1)), int(tm.group(2))
                if "–" in tm.group(0) or "-" in tm.group(0):
                    for n in range(a, b + 1):
                        covered_tips.add(n)
                else:
                    covered_tips.add(b)
        for tm in re.finditer(r"\(Tip\s+(\d+)\)", text):
            covered_tips.add(int(tm.group(1)))
        for tm in re.finditer(r"\(Tips\s+([\d,\s&–-]+)\)", text):
            for num in re.findall(r"\d+", tm.group(1)):
                covered_tips.add(int(num))

    print(f"  OK {sdir.name:36s} {len(lines):3d} lines")

missing_tips = sorted(set(range(1, 71)) - covered_tips)
if missing_tips:
    errors.append(f"Missing tip coverage in domain skills: {missing_tips}")
else:
    print(f"\nTip coverage: 70/70 tips verified across {len(skill_dirs) - 1} domain skills (+ 1 navigator).")

catalog = ROOT / "sources" / "google-2026-70-tips-catalog.md"
if not catalog.is_file():
    errors.append("Missing sources/google-2026-70-tips-catalog.md")

for doc_rel in ("README.md", "docs/README_CN.md"):
    doc_path = ROOT / doc_rel
    if not doc_path.is_file():
        errors.append(f"Missing {doc_rel}")
        continue
    doc_text = doc_path.read_text(encoding="utf-8")
    refs = re.findall(r"\[[^\]]+\]\(([^)]+)\)", doc_text)
    refs += re.findall(r'(?:src|href)="([^"]+)"', doc_text)
    for ref in refs:
        if ref.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if not (doc_path.parent / ref).resolve().is_file():
            errors.append(f"{doc_rel}: broken relative link '{ref}'")

if warnings:
    print("\nWARNINGS:")
    for w in warnings:
        print(" -", w)

if errors:
    print("\nERRORS:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print("\nALL CHECKS PASSED.")
