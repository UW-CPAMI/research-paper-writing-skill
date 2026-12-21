#!/usr/bin/env python3
"""Build the uploadable skill packages.

Creates, in dist/:
  research-paper-writing.zip    for claude.ai, Gemini, Perplexity, ChatGPT
  research-paper-writing.skill  the same archive under the .skill extension

The archive's root is the research-paper-writing/ folder (as claude.ai
requires). It also contains LICENSE.txt (CC BY 4.0), LICENSE-CODE.txt (MIT),
and NOTICE-full.md from the repository root. The build checks the SKILL.md
frontmatter first and is reproducible: entries are sorted and timestamps fixed.

Usage: python3 tools/build.py [--out DIR]
Standard library only. Part of research-paper-writing-skill (MIT License).
"""
import argparse
import hashlib
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "research-paper-writing"
SKILL_DIR = os.path.join(ROOT, "skill", NAME)
EXTRA = [("LICENSE", "LICENSE.txt"), ("LICENSE-CODE", "LICENSE-CODE.txt"), ("NOTICE.md", "NOTICE-full.md")]
SKIP_DIRS = {"__pycache__", ".pytest_cache", ".git"}
SKIP_FILES = {".DS_Store", "Thumbs.db"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def frontmatter(path):
    """Return the SKILL.md frontmatter as a dict of top-level scalar fields."""
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit("SKILL.md: missing YAML frontmatter")
    fields = {}
    for line in m.group(1).splitlines():
        km = re.match(r"([A-Za-z_-]+):\s*(.*)$", line)
        if km:
            fields[km.group(1)] = km.group(2).strip().strip('"')
    return fields, text


def check_skill():
    """Check the rules of the Agent Skills specification and the clients' limits."""
    fields, text = frontmatter(os.path.join(SKILL_DIR, "SKILL.md"))
    errors = []
    name, desc = fields.get("name", ""), fields.get("description", "")
    if name != NAME:
        errors.append("name '%s' must match the folder name '%s'" % (name, NAME))
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("name must be 1-64 lowercase letters, digits, and single hyphens")
    if re.search(r"claude|anthropic", name):
        errors.append("name must not contain reserved words")
    if not desc or len(desc) > 1024:
        errors.append("description must be 1-1024 characters (has %d)" % len(desc))
    if re.search(r"<[^>]+>", name + desc):
        errors.append("name and description must not contain XML tags")
    lines = text.count("\n") + 1
    if lines >= 500:
        errors.append("SKILL.md has %d lines; keep it under 500" % lines)
    if len(text.encode("utf-8")) > 24 * 1024:
        errors.append("SKILL.md is over 24 KB (Antigravity preload limit)")
    if errors:
        raise SystemExit("SKILL.md check failed:\n  " + "\n  ".join(errors))
    return lines, len(desc)


def skill_files():
    for base, dirs, files in os.walk(SKILL_DIR):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for fn in sorted(files):
            if fn in SKIP_FILES or fn.endswith(".pyc"):
                continue
            full = os.path.join(base, fn)
            yield full, NAME + "/" + os.path.relpath(full, SKILL_DIR).replace(os.sep, "/")


def write_zip(target):
    entries = list(skill_files())
    entries += [(os.path.join(ROOT, src), NAME + "/" + dst) for src, dst in EXTRA]
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for full, arc in sorted(entries, key=lambda e: e[1]):
            info = zipfile.ZipInfo(arc, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            mode = 0o755 if arc.endswith(".py") and "/scripts/" in arc else 0o644
            info.external_attr = (0o100000 | mode) << 16
            with open(full, "rb") as fh:
                z.writestr(info, fh.read())
    return len(entries)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=os.path.join(ROOT, "dist"), help="output folder (default: dist/)")
    args = ap.parse_args(argv)
    lines, desc_len = check_skill()
    os.makedirs(args.out, exist_ok=True)
    print("SKILL.md ok: %d lines, description %d characters" % (lines, desc_len))
    for ext in (".zip", ".skill"):
        target = os.path.join(args.out, NAME + ext)
        n = write_zip(target)
        print("%s  %d files  %d bytes  sha256 %s" % (os.path.relpath(target), n, os.path.getsize(target), sha256(target)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
