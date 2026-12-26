"""Repository checks: skill format, prompt limits, platform guides, build, links.

Run from the repository root:  python -m pytest -q
"""
import glob
import os
import re
import sys
import zipfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skill", "research-paper-writing")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build  # noqa: E402
import check_links  # noqa: E402


def prompt_block(name):
    text = open(os.path.join(ROOT, "prompts", name), encoding="utf-8").read()
    m = re.search(r"````markdown\n(.*?)\n````", text, re.S)
    assert m, "%s: prompt block not found" % name
    return m.group(1)


def test_skill_frontmatter_follows_the_specification():
    lines, desc_len = build.check_skill()  # raises SystemExit on any violation
    assert lines < 500 and 0 < desc_len <= 1024


def test_skill_references_exist():
    text = open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8").read()
    for rel in set(re.findall(r"`((?:references|scripts|assets)/[\w./-]+)`", text)):
        assert os.path.exists(os.path.join(SKILL, rel)), rel


def test_rule_ids_cited_in_skill_and_prompts_exist():
    defined = set()
    for path in glob.glob(os.path.join(SKILL, "references", "*.md")):
        defined |= set(re.findall(r"^\*\*([A-Z]+\.\d+)\b", open(path, encoding="utf-8").read(), re.M))
    texts = [open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8").read(),
             prompt_block("system-prompt-full.md"), prompt_block("system-prompt-compact.md")]
    cited = set()
    for t in texts:
        cited |= set(re.findall(r"\b(IN|CL|ST|LG|FM|LY|CI|AX|AI|PR|SB|CH|FG|FORMAL)\.(\d+)\b", t))
    missing = sorted("%s.%s" % c for c in cited if "%s.%s" % c not in defined)
    assert not missing, missing


def test_compact_prompt_fits_8000_characters():
    assert len(prompt_block("system-prompt-compact.md")) <= 8000


def test_full_prompt_is_complete():
    block = prompt_block("system-prompt-full.md")
    for heading in ("# Non-negotiable rules", "# Precedence", "# Modes", "# Output format"):
        assert heading in block


@pytest.mark.parametrize("path", sorted(glob.glob(os.path.join(ROOT, "platforms", "*.md"))))
def test_platform_guides_are_dated_and_sourced(path):
    text = open(path, encoding="utf-8").read()
    if path.endswith("manual.md"):
        return
    assert re.search(r"Checked on \d{4}-\d{2}-\d{2}", text), "missing 'Checked on' date"
    assert "## Documentation" in text and "https://" in text.split("## Documentation")[1]


def test_build_creates_uploadable_archive(tmp_path):
    assert build.main(["--out", str(tmp_path)]) == 0
    for ext in (".zip", ".skill"):
        with zipfile.ZipFile(str(tmp_path / ("research-paper-writing" + ext))) as z:
            names = z.namelist()
    assert all(n.startswith("research-paper-writing/") for n in names)
    for required in ("SKILL.md", "NOTICE.md", "NOTICE-full.md", "LICENSE", "SECURITY.md",
                     "scripts/lint_paper.py", "references/writing-rules.md"):
        assert "research-paper-writing/" + required in names
    assert not any("__pycache__" in n or n.endswith(".pyc") for n in names)


def test_skill_license_contains_both_license_texts():
    """The skill folder is often copied alone, so its LICENSE must carry both full texts."""
    skill = open(os.path.join(ROOT, "skill", "research-paper-writing", "LICENSE"), encoding="utf-8").read()
    for name in ("LICENSE", "LICENSE-CODE"):
        assert open(os.path.join(ROOT, name), encoding="utf-8").read().strip() in skill, name


def test_relative_links_resolve(capsys):
    assert check_links.main([]) == 0, capsys.readouterr().out


def text_files():
    skip = {".git", "dist", "__pycache__", ".pytest_cache"}
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in skip]
        for fn in files:
            if fn.endswith((".md", ".tex", ".bib", ".py", ".cff", ".yml", ".txt")) or fn in ("LICENSE", "LICENSE-CODE"):
                yield os.path.join(base, fn)


def test_no_email_addresses_in_repository_text():
    email = re.compile(r"[A-Za-z0-9._%+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}")
    allowed = {"noreply@anthropic.com",
               "milonislam@cse.kuet.ac.bd"}  # public work address, listed at the owner's request
    found = []
    for path in text_files():
        for m in email.finditer(open(path, encoding="utf-8", errors="replace").read()):
            if m.group(0) not in allowed:
                found.append("%s: %s" % (os.path.relpath(path, ROOT), m.group(0)))
    assert not found, found


def test_planning_notes_are_ignored():
    assert "PROJECT_BRIEF.md" in open(os.path.join(ROOT, ".gitignore"), encoding="utf-8").read()


def test_claude_plugin_manifests_agree():
    """The marketplace entry and plugin.json must agree, and the skills path must hold the skill."""
    import json
    plugin = json.load(open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8"))
    market = json.load(open(os.path.join(ROOT, ".claude-plugin", "marketplace.json"), encoding="utf-8"))
    entry = [p for p in market["plugins"] if p["name"] == plugin["name"]]
    assert len(entry) == 1
    assert entry[0]["version"] == plugin["version"]
    assert entry[0]["source"] == "./"
    skills_dir = os.path.normpath(os.path.join(ROOT, plugin["skills"]))
    assert os.path.isfile(os.path.join(skills_dir, "research-paper-writing", "SKILL.md"))
