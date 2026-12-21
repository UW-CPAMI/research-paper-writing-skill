"""Tests for skill/research-paper-writing/scripts/lint_paper.py.

Run from the repository root:  python -m pytest -q
"""
import json
import os
import subprocess
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skill", "research-paper-writing", "scripts", "lint_paper.py")
GOOD = os.path.join(ROOT, "examples", "good-paper", "main.tex")
BAD = os.path.join(ROOT, "examples", "bad-paper", "main.tex")

sys.path.insert(0, os.path.dirname(SCRIPT))
import lint_paper  # noqa: E402


def run(*args):
    proc = subprocess.run([sys.executable, SCRIPT] + list(args), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, universal_newlines=True, cwd=ROOT)
    return proc.returncode, proc.stdout


def rules(findings, severities=("error", "warn", "info")):
    return {f[1] for f in findings if f[0] in severities}


# ------------------------------------------------------------- good example
@pytest.mark.parametrize("opts", [
    {},
    {"profile": "formal"},
    {"anon": True},
    {"venue": "journal"},
    {"profile": "formal", "anon": True},
])
def test_good_paper_has_no_errors_or_warnings(opts):
    findings, _, bibs = lint_paper.lint(GOOD, **opts)
    assert bibs, "refs.bib should be found from \\bibliography"
    serious = [f for f in findings if f[0] in ("error", "warn")]
    assert serious == [], serious


def test_good_paper_exit_code_zero_even_with_fail_on_warn():
    code, out = run(GOOD, "--fail-on", "warn")
    assert code == 0, out


# -------------------------------------------------------------- bad example
EXPECTED_BAD = {
    # integrity
    "IN.2", "IN.5", "IN.10",
    # structure and abstract
    "ST.12", "ST.13", "CH.1", "ST.10",
    # language
    "LG.2", "LG.3", "LG.6", "LG.7", "LG.8", "LG.10", "LG.12", "LG.14", "LG.15",
    # formatting and layout
    "FM.1", "FM.4", "FM.6", "FM.8", "LY.4",
    # figures and tables
    "FG.17", "FG.28",
    # citations and bibliography
    "CI.2", "CI.3", "CI.5", "CI.6", "CI.7", "CI.8", "CI.11",
    # appendix refs and source hygiene
    "AX.4", "SB.3",
    # optional profile
    "FORMAL.1", "FORMAL.2", "FORMAL.3", "FORMAL.4",
}


def test_bad_paper_triggers_every_planted_rule():
    findings, _, _ = lint_paper.lint(BAD, anon=True, profile="formal")
    missing = EXPECTED_BAD - rules(findings)
    assert not missing, "rules not triggered: %s" % sorted(missing)


def test_bad_paper_errors():
    findings, _, _ = lint_paper.lint(BAD)
    errors = rules(findings, ("error",))
    assert {"IN.5", "CI.7", "CI.2", "AX.4"} <= errors


def test_profile_is_off_by_default():
    findings, _, _ = lint_paper.lint(BAD)
    assert not any(r.startswith("FORMAL") for r in rules(findings))
    assert "FM.2" in rules(findings)       # long dash reported under the default rule
    assert "LG.13" in rules(findings)      # 'We' runs reported when the profile is off


def test_anon_checks_only_with_flag():
    findings, _, _ = lint_paper.lint(BAD)
    assert "IN.10" not in rules(findings)


def test_journal_venue_relaxes_conference_rules():
    findings, _, _ = lint_paper.lint(BAD, venue="journal")
    got = rules(findings)
    assert "LY.4" not in got
    assert not any(f[1] == "CI.6" and "pages" in f[4] for f in findings)


def test_bad_paper_exit_codes():
    code, _ = run(BAD)
    assert code == 1
    code, _ = run(BAD, "--fail-on", "never")
    assert code == 0


def test_json_output():
    code, out = run(BAD, "--format", "json", "--fail-on", "never")
    data = json.loads(out)
    assert data["findings"]
    assert {"severity", "rule", "file", "line", "message", "snippet"} <= set(data["findings"][0])


def test_missing_file_is_usage_error():
    code, _ = run(os.path.join(ROOT, "no-such-file.tex"))
    assert code == 2


def find(findings, rule):
    return [f for f in findings if f[1] == rule]


def test_findings_point_at_the_right_lines():
    findings, _, _ = lint_paper.lint(BAD)
    assert any(f[3] == 34 and "57-word" in f[4] for f in find(findings, "LG.6"))
    assert [f[3] for f in find(findings, "LG.13")] == [33]
    assert [f[3] for f in find(findings, "LG.15")] == [23]
    assert [f[3] for f in find(findings, "ST.13")] == [23]
    assert 80 in [f[3] for f in find(findings, "LY.4")]  # \vspace{-3mm} before \section


def test_title_in_preamble_gets_word_checks():
    findings, _, _ = lint_paper.lint(BAD)
    assert any(f[3] == 15 for f in find(findings, "LG.2"))


def test_snippets_keep_abbreviations():
    findings, _, _ = lint_paper.lint(BAD)
    snippet = [f for f in find(findings, "LG.6") if f[3] == 34][0][5]
    assert "e.g." in snippet


# ---------------------------------------------------------- input handling
def test_input_files_are_followed(tmp_path):
    (tmp_path / "main.tex").write_text(
        "\\documentclass{article}\n\\begin{document}\n\\input{intro}\n\\end{document}\n")
    (tmp_path / "intro.tex").write_text("This isn't a novel idea.\n")
    findings, rows, _ = lint_paper.lint(str(tmp_path / "main.tex"))
    assert {"LG.10", "LG.2"} <= rules(findings)
    assert any(r[0].endswith("intro.tex") for r in rows)


def test_comments_are_ignored(tmp_path):
    (tmp_path / "main.tex").write_text(
        "\\documentclass{article}\n\\begin{document}\n% This is a novel comment.\nPlain text.\n\\end{document}\n")
    findings, _, _ = lint_paper.lint(str(tmp_path / "main.tex"))
    assert "LG.2" not in rules(findings)


def test_plain_mode_skips_code_and_tables(tmp_path):
    md = tmp_path / "note.md"
    md.write_text("# Title\n\n```\nnovel code block\n```\n\n| novel | table |\n|---|---|\n\n"
                  "Use `novel` in code only.\n\nThis text is very clear.\n")
    findings, _, _ = lint_paper.lint(str(md))
    got = rules(findings)
    assert "LG.2" not in got
    assert "LG.3" in got


# ------------------------------------------------------- repository prose
def test_readme_passes_word_checks():
    """README sanity pass: no hype, AI-sounding words, intensifiers, or contractions."""
    findings, _, _ = lint_paper.lint(os.path.join(ROOT, "README.md"), plain=True)
    serious = [f for f in findings if f[0] in ("error", "warn") and f[1] != "IN.2"]
    assert serious == [], serious
