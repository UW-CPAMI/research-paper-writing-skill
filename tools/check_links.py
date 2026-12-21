#!/usr/bin/env python3
"""Check the links in the repository's Markdown files.

Relative links (files, folders, and #anchors in Markdown files) must resolve;
any broken one fails the check. With --external, http(s) links are also
requested; failures are listed, and they fail the check only with --strict,
because some sites refuse automated requests (HTTP 403 or 429).

Usage: python3 tools/check_links.py [--external] [--strict]
Standard library only. Part of research-paper-writing-skill (MIT License).
"""
import argparse
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "dist", "__pycache__", ".pytest_cache", "node_modules"}
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|<(https?://[^>\s]+)>")
BARE_URL = re.compile(r"(?<![(<\[`])\bhttps?://[^\s)>\]`'\"*]+")
FENCE = re.compile(r"^\s*(```|~~~)")
# Placeholder or example URLs that are not meant to resolve.
IGNORE_URLS = ("https://github.com/user/repo.git", "https://api.deepseek.com/anthropic",
               "https://api.groq.com/openai/v1", "https://api.deepseek.com")


def md_files():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for fn in sorted(files):
            if fn.endswith(".md") and fn != "PROJECT_BRIEF.md":
                yield os.path.join(base, fn)


def slug(heading):
    """GitHub-style anchor for a heading."""
    h = re.sub(r"[`*_]|<[^>]+>", "", heading.strip().lower())
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def anchors(path):
    found, counts, in_fence = set(), {}, False
    for line in open(path, encoding="utf-8"):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        m = None if in_fence else re.match(r"#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            s = slug(m.group(1))
            n = counts.get(s, 0)
            counts[s] = n + 1
            found.add(s if n == 0 else "%s-%d" % (s, n))
    return found


def links(path):
    """Yield (line_number, target) for links outside code fences and inline code."""
    in_fence = False
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        text = re.sub(r"`[^`]*`", "", line)
        seen = set()
        for m in LINK.finditer(text):
            target = m.group(1) or m.group(2)
            seen.add(target)
            yield i, target
        for m in BARE_URL.finditer(text):
            url = m.group(0).rstrip(".,;:")
            if url not in seen:
                yield i, url


def check_relative(path, target):
    target, _, frag = target.partition("#")
    dest = os.path.normpath(os.path.join(os.path.dirname(path), target)) if target else path
    if not os.path.exists(dest):
        return "missing file or folder"
    if frag and dest.endswith(".md") and frag not in anchors(dest):
        return "missing anchor #%s" % frag
    return None


def check_external(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (link check)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return None if r.status < 400 else "HTTP %d" % r.status
    except urllib.error.HTTPError as e:
        return "HTTP %d" % e.code
    except Exception as e:  # network errors, timeouts
        return type(e).__name__


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--external", action="store_true", help="also request http(s) links")
    ap.add_argument("--strict", action="store_true", help="fail on broken external links too")
    args = ap.parse_args(argv)

    broken, external, n_rel = [], {}, 0
    for path in md_files():
        for ln, target in links(path):
            where = "%s:%d" % (os.path.relpath(path, ROOT), ln)
            if target.startswith(("http://", "https://")):
                external.setdefault(target, []).append(where)
            elif target.startswith("mailto:"):
                continue
            else:
                n_rel += 1
                err = check_relative(path, target)
                if err:
                    broken.append("%s  %s  (%s)" % (where, target, err))

    print("relative links: %d checked, %d broken" % (n_rel, len(broken)))
    for b in broken:
        print("  " + b)

    ext_broken = []
    if args.external:
        for url in sorted(external):
            if url in IGNORE_URLS or "/releases/latest" in url:
                continue
            err = check_external(url)
            if err:
                ext_broken.append("%s  (%s)  in %s" % (url, err, ", ".join(external[url][:3])))
        print("external links: %d checked, %d failed" % (len(external), len(ext_broken)))
        for b in ext_broken:
            print("  " + b)

    return 1 if broken or (args.strict and ext_broken) else 0


if __name__ == "__main__":
    sys.exit(main())
