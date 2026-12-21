#!/usr/bin/env python3
"""Lint a LaTeX paper (or a Markdown/plain-text file) against the writing rules
of the research-paper-writing skill.

Usage:
    python3 lint_paper.py main.tex [--bib refs.bib ...] [--venue conference|journal]
                          [--anon] [--profile formal] [--max N]
                          [--format text|json] [--fail-on error|warn|never]
    python3 lint_paper.py README.md --plain      # word-level checks only

The linter follows \\input and \\include, and finds .bib files from
\\bibliography{} or \\addbibresource{} when --bib is not given. Every finding
carries a rule ID from references/writing-rules.md (IN, CL, ST, LG, FM, LY, CI,
AX, SB, CH, FORMAL) or references/figures-tables.md (FG). Findings are
candidates: confirm each one by reading the text before reporting it.

Exit status: 0 when no finding reaches the --fail-on level (default: error),
1 otherwise, 2 for usage errors. Standard library only; Python 3.8+.

Part of research-paper-writing-skill. Code: MIT License. Rule texts: CC BY 4.0.
"""
import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict

__version__ = "1.0.0"

# ----------------------------------------------------------------- word lists
# LG.2 (source: PW L.2)
HYPE = ["novel", "critical", "crucial", "great", "groundbreaking", "remarkable",
        "remarkably", "unprecedented", "revolutionary", "excellent", "superior",
        "outstanding", "impressive", "powerful", "cutting-edge", "game-changing"]
# LG.8 (source: PW L.6; MI Natural human style)
AI_WORDS = ["delve", "delves", "delving", "underscore", "underscores",
            "underscoring", "showcase", "showcases", "showcasing", "pivotal",
            "intricate", "tapestry", "realm", "multifaceted", "meticulous",
            "meticulously", "seamless", "seamlessly", "harness", "harnesses",
            "harnessing", "paramount", "commendable", "embark", "unveil",
            "unveils", "holistic", "synergy", "boasts", "it is worth noting",
            "plays a crucial role", "plays a pivotal role", "in the realm of",
            "a testament to", "shed light on", "sheds light on", "navigate the"]
# FORMAL.3 (optional profile)
FORMAL_CONNECTORS = ["thereby", "furthermore", "moreover", "additionally", "notably",
                     "leverage", "leverages", "leveraging", "leveraged", "emerges as",
                     "emerge as", "is observed to", "are observed to",
                     "a growing line of work"]
# LG.7 (source: PW L.5)
UNSUPPORTED = ["commonly assumed", "widely believed", "it is well known",
               "well-known that", "widely accepted", "conventional wisdom",
               "it is generally believed", "commonly believed", "widely assumed"]
# LG.3 (source: MI Sentences and style; Kallestinova2011 R4)
INTENSIFIERS = ["clearly", "obviously", "very", "really", "extremely",
                "undoubtedly", "certainly", "quite", "basically"]
# LG.15 (source: MI-J Abstract; Ecarnot2015 3.3)
JUDGMENTAL = ["surprisingly", "interestingly", "remarkably", "astonishingly"]
# LG.14 (source: MI Final Checklist)
US_UK = [("color", "colour"), ("behavior", "behaviour"), ("favor", "favour"),
         ("neighbor", "neighbour"), ("labeled", "labelled"), ("labeling", "labelling"),
         ("modeling", "modelling"), ("modeled", "modelled"), ("center", "centre"),
         ("analyze", "analyse"), ("optimize", "optimise"), ("optimization", "optimisation"),
         ("generalize", "generalise"), ("generalization", "generalisation"),
         ("normalize", "normalise"), ("normalization", "normalisation"),
         ("regularization", "regularisation"), ("utilize", "utilise"),
         ("recognize", "recognise"), ("characterize", "characterise"),
         ("defense", "defence"), ("gray", "grey"), ("traveled", "travelled")]
CITE_VERBS = ("show|shows|showed|propose|proposes|proposed|find|finds|found|"
              "demonstrate|demonstrates|demonstrated|introduce|introduces|"
              "introduced|use|uses|used|present|presents|presented|argue|argues|"
              "argued|report|reports|reported|observe|observes|observed|"
              "develop|develops|developed|suggest|suggests|suggested|study|"
              "studies|studied|extend|extends|extended")

PLACEHOLDER = re.compile(r"\[(TODO[^\]]*|CITATION NEEDED|FIGURE\s*\d+[^\]]*|CHECK[^\]]*)\]", re.I)
INJECTION = re.compile(r"ignore (all |any )?(previous|prior|above) instructions|"
                       r"(language model|LLM|AI) reviewer|give (this paper )?a (positive|high|strong) "
                       r"(review|score|rating)|recommend accept(ance)?|as an AI (language )?model", re.I)
TEMPLATE_CHANGES = re.compile(
    r"\\usepackage(\[[^\]]*\])?\{(geometry|savetrees|fullpage)\}|\\linespread\{|"
    r"\\renewcommand\{?\\baselinestretch|"
    r"\\(setlength|addtolength)\{?\\(textheight|textwidth|topmargin|oddsidemargin|"
    r"evensidemargin|columnsep|headsep|footskip|parskip|baselineskip)\b")
ANON = re.compile(r"\b(our|my) (own )?(previous|prior|earlier|recent|past) (work|paper|study|studies|method|approach)|"
                  r"github\.com/|drive\.google|dropbox\.com|\\thanks\{|grant (no\.|number|#)|"
                  r"\\section\*?\{acknowledg|\\begin\{ack(nowledg\w*)?\}", re.I)
CONTRACTION = re.compile(
    r"\b(\w+n't|it's|that's|there's|we're|they're|you're|let's|we've|"
    r"they've|I'm|we'll|it'll|what's|here's)\b", re.I)

SEVERITIES = ("error", "warn", "info")


class Linter(object):
    """Collects findings: (severity, rule, file, line, message, snippet)."""

    def __init__(self):
        self.findings = []

    def add(self, sev, rule, f, ln, msg, snip=""):
        self.findings.append((sev, rule, f, ln, msg, snip.strip()[:110]))


# ------------------------------------------------------------- tex loading
def strip_comment(line):
    out, i = [], 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line):
            out.append(line[i:i + 2])
            i += 2
            continue
        if c == "%":
            break
        out.append(c)
        i += 1
    return "".join(out)


def load_tex(path, seen=None):
    """Return a list of (file, lineno, comment-stripped line, raw line)."""
    seen = seen if seen is not None else set()
    path = os.path.abspath(path)
    if path in seen or not os.path.exists(path):
        return []
    seen.add(path)
    base = os.path.dirname(path)
    rows = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for i, raw in enumerate(fh, 1):
            raw = raw.rstrip("\n")
            s = strip_comment(raw)
            rows.append((path, i, s, raw))
            for m in re.finditer(r"\\(?:input|include)\{([^}]+)\}", s):
                sub = m.group(1)
                if not sub.endswith(".tex"):
                    sub += ".tex"
                rows.extend(load_tex(os.path.join(base, sub), seen))
    return rows


def load_plain(path):
    """Rows for Markdown or plain text, skipping code blocks, tables and rules."""
    rows, fence = [], False
    path = os.path.abspath(path)
    with open(path, encoding="utf-8", errors="replace") as fh:
        for i, raw in enumerate(fh, 1):
            raw = raw.rstrip("\n")
            if raw.lstrip().startswith("```"):
                fence = not fence
                continue
            if fence or re.match(r"^\s*(\||-{3,}\s*$|<)", raw):
                continue
            s = re.sub(r"`[^`]*`", " ", raw)            # inline code
            s = re.sub(r"\]\([^)]*\)", "]", s)          # link targets
            s = re.sub(r"https?://\S+", " ", s)          # bare URLs
            s = re.sub(r"\"[^\"]*\"|\u201c[^\u201d]*\u201d", " ", s)  # quoted titles and quotations
            rows.append((path, i, s, raw))
    return rows


SKIP_ENVS = ("verbatim", "lstlisting", "minted", "comment", "algorithmic",
             "equation", "align", "math", "displaymath", "eqnarray", "tikzpicture")


def prose_rows(rows):
    """Rows inside the document body and outside verbatim/math environments.

    A \\title line in the preamble is included, so the title gets word checks.
    """
    depth, in_doc = 0, False
    has_doc = any("\\begin{document}" in r[2] for r in rows)
    for r in rows:
        s = r[2]
        if "\\begin{document}" in s:
            in_doc = True
            continue
        if has_doc and not in_doc:
            if re.match(r"\s*\\title\s*[\[{]", s):
                yield r
            continue
        if "\\end{document}" in s:
            break
        for env in SKIP_ENVS:
            if re.search(r"\\begin\{%s\*?\}" % env, s):
                depth += 1
            if re.search(r"\\end\{%s\*?\}" % env, s):
                depth = max(0, depth - 1)
        if depth == 0:
            yield r


def rel(f):
    try:
        return os.path.relpath(f)
    except ValueError:
        return f


def word_re(words):
    return re.compile(r"(?<![\w\\-])(" + "|".join(re.escape(w) for w in words) + r")(?![\w-])", re.I)


# ----------------------------------------------------------------- word checks
def check_words(L, prose, profile, plain=False):
    """Word- and sentence-level checks shared by LaTeX and plain-text modes."""
    hype_re, ai_re = word_re(HYPE), word_re(AI_WORDS)
    formal_re, unsup_re, inten_re = word_re(FORMAL_CONNECTORS), word_re(UNSUPPORTED), word_re(INTENSIFIERS)
    dash_count = 0
    for f, ln, s, raw in prose:
        txt = re.sub(r"\\(label|ref|eqref|cref|Cref|autoref|url|href|includegraphics|"
                     r"cite[pt]?|citeauthor|citeyear|bibliography\w*|usepackage|"
                     r"documentclass|newcommand|renewcommand|definecolor)\*?(\[[^\]]*\])*\{[^}]*\}",
                     " ", s)
        if not txt.strip():
            continue
        for m in CONTRACTION.finditer(txt):
            L.add("warn", "LG.10", f, ln, "contraction '%s'" % m.group(0), raw)
        for m in hype_re.finditer(txt):
            L.add("warn", "LG.2", f, ln, "self-praising word '%s' (confirm it is not a technical term)" % m.group(0), raw)
        for m in ai_re.finditer(txt):
            L.add("warn", "LG.8", f, ln, "AI-sounding word or phrase '%s'" % m.group(0), raw)
        for m in inten_re.finditer(txt):
            L.add("warn", "LG.3", f, ln, "intensifier '%s'" % m.group(0), raw)
        for m in unsup_re.finditer(s):
            sent_end = s.find(".", m.end())
            seg = s[m.start(): sent_end if sent_end > 0 else len(s)]
            if "\\cite" not in seg:
                L.add("warn", "LG.7", f, ln, "'%s' without a citation in the same sentence" % m.group(0), raw)
        if profile == "formal":
            for m in formal_re.finditer(txt):
                L.add("warn", "FORMAL.3", f, ln, "stock connector '%s'" % m.group(0), raw)
            for m in re.finditer(r"(?<![\w\\])(we|our|ours|us|ourselves)(?![\w])", txt, re.I):
                L.add("warn", "FORMAL.1", f, ln, "first person '%s'" % m.group(0), raw)
            if not plain and re.search(r"supplementa(ry|l)", txt, re.I):
                L.add("warn", "FORMAL.4", f, ln, "mentions 'supplementary'; refer to appendix sections by label", raw)
        # dashes (FM.2; FORMAL.2 under the profile)
        em = s.count("\u2014") + (0 if plain else len(re.findall(r"(?<!-)---(?!-)", s)))
        en_words = len(re.findall(r"[A-Za-z]\s*\u2013\s*[A-Za-z]", s))
        if not plain:
            en_words += len(re.findall(r"[A-Za-z\}]\s*--(?!-)\s*[A-Za-z\\]", s))
        if em:
            dash_count += em
            L.add("warn", "FORMAL.2" if profile == "formal" else "FM.2", f, ln, "long dash in prose", raw)
        if en_words:
            dash_count += en_words
            L.add("info", "FM.2", f, ln, "dash used as punctuation between words", raw)
        # e.g. / i.e. (LG.12)
        for m in re.finditer(r"(?<![A-Za-z\\])(e\.g\.|i\.e\.)(?!,)(?!\})(?!\s*\\)", s):
            L.add("warn", "LG.12", f, ln, "'%s' not followed by a comma" % m.group(1), raw)
        for m in re.finditer(r"(?<![A-Za-z\\.])(eg|ie|e\.g|i\.e)(?=[\s,])(?!\.)", s):
            L.add("warn", "LG.12", f, ln, "malformed '%s' (write 'e.g.,' or 'i.e.,')" % m.group(1), raw)
        # placeholders (IN.2) and TODO markers (SB.3)
        phs = [m.group(0) for m in PLACEHOLDER.finditer(s)]
        for ph in phs:
            L.add("warn", "IN.2", f, ln, "placeholder %s still in the text" % ph, raw)
        if not phs and re.search(r"\b(TODO|FIXME|XXX|TBD)\b", s):
            L.add("warn", "SB.3", f, ln, "TODO/FIXME marker in the text", raw)
    if dash_count > 2:
        L.add("warn", "FM.2", "(paper)", 0, "%d dashes used as punctuation in prose; keep to a couple at most" % dash_count)
    check_sentences(L, prose, profile)
    check_english_variant(L, prose)


# ----------------------------------------------------------------- tex checks
def check_tex(L, rows, profile, venue="conference", anon=False):
    prose = list(prose_rows(rows))
    check_words(L, prose, profile)
    eg_italic, eg_plain = 0, 0
    for f, ln, s, raw in prose:
        eg_italic += len(re.findall(r"\\(emph|textit)\{(e\.g\.|i\.e\.)", s))
        eg_plain += len(re.findall(r"(?<!\{)(e\.g\.|i\.e\.)", s))
        # citations (CI.8, CI.5)
        for m in re.finditer(r"([A-Za-z0-9.,;:)\]])\\cite[pt]?\b", s):
            L.add("warn", "CI.8", f, ln, "no space before citation", raw)
        subj = re.search(r"\\citep(\[[^\]]*\])*\{[^}]*\}\s+(%s)\b" % CITE_VERBS, s)
        if subj:
            L.add("warn", "CI.5", f, ln, "\\citep used as sentence subject; use \\citet", raw)
        elif re.search(r"(?:^|[.!?]\s+)\\citep\{", s):
            L.add("warn", "CI.5", f, ln, "sentence starts with \\citep; use \\citet", raw)
        for m in re.finditer(r"(?:^|[.!?]\s+)\\cite\{[^}]*\}\s+(%s)\b" % CITE_VERBS, s):
            L.add("warn", "CI.5", f, ln, "numeric citation used as sentence subject ('[12] show'); name the authors", raw)
        for m in re.finditer(r"\b(in|by|of|from)\s+\\citet\{", s):
            L.add("info", "CI.5", f, ln, "'%s \\citet{...}': check whether \\citep reads better" % m.group(1), raw)
        # precision (FM.6)
        for m in re.finditer(r"(?<![\d.])(\d+\.\d{2,})\s*(\\%|%)", s):
            L.add("info", "FM.6", f, ln, "%s%% has 2+ decimals; one is usually enough (suggest, never change)" % m.group(1), raw)
        # bold overuse (FM.3)
        nb = len(re.findall(r"\\textbf\{", s))
        if nb >= 3 and "&" not in s:
            L.add("info", "FM.3", f, ln, "%d bold spans on one line" % nb, raw)
    if eg_italic and eg_plain - eg_italic > 0:
        L.add("warn", "FM.1", "(paper)", 0, "'e.g.'/'i.e.' italic in %d places and plain in %d; pick one" % (eg_italic, eg_plain - eg_italic))
    check_structure(L, rows)
    check_consistency(L, prose)
    check_floats(L, rows)
    check_comments(L, rows)
    check_abstract(L, rows)
    check_integrity(L, rows, venue, anon)


def clean_for_sentences(s):
    s = re.sub(r"\$[^$]*\$", "X", s)
    s = re.sub(r"\\(cite[pt]?|citeauthor|ref|eqref|cref|Cref|autoref|label|url|href)\*?(\[[^\]]*\])*\{[^}]*\}", "", s)
    s = re.sub(r"\\(textbf|emph|textit|texttt|textsc|method)\*?\{([^}]*)\}", r"\2", s)
    s = re.sub(r"\\[A-Za-z]+(?![A-Za-z{\[*])", "M", s)  # bare macros (e.g., \\method) count as a word
    s = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?", " ", s)
    s = s.replace("{", "").replace("}", "").replace("~", " ")
    for abbr in ("e.g.", "i.e.", "et al.", "Fig.", "Figs.", "Eq.", "Eqs.", "Sec.", "Tab.",
                 "vs.", "etc.", "cf.", "approx.", "resp.", "No."):
        s = s.replace(abbr, abbr.replace(".", "\x02"))  # protected from sentence splitting
    return re.sub(r"\s+", " ", s).strip()


def paragraphs(prose):
    """Group prose lines into paragraphs: (file, [(line_number, text), ...])."""
    paras, cur, f_cur = [], [], None
    boundary = re.compile(r"^\s*(\\(section|subsection|paragraph|begin|end|item|caption|"
                          r"includegraphics|centering|label|maketitle|bibliography)|#|[-*+] |\d+\. )")
    for f, ln, s, raw in prose:
        if not s.strip() or boundary.match(s) or "&" in s:
            if cur:
                paras.append((f_cur, cur))
            cur = []
            if re.match(r"^\s*\\paragraph\{[^}]*\}\s*\S", s):
                cur, f_cur = [(ln, re.sub(r"^\s*\\paragraph\{[^}]*\}", "", s))], f
            continue
        if not cur:
            f_cur = f
        cur.append((ln, s))
    if cur:
        paras.append((f_cur, cur))
    return paras


MARK = re.compile(r"\x01(\d+)\x01")


def check_sentences(L, prose, profile):
    """LG.6 sentence length and LG.13 runs of sentences starting with 'We'.

    Each line is prefixed with a marker carrying its line number, so every
    finding points at the line where its sentence starts.
    """
    lengths = []
    for f, lines in paragraphs(prose):
        t = clean_for_sentences(" ".join("\x01%d\x01 %s" % (ln, s) for ln, s in lines))
        pieces = re.split(r"(?<=[.!?])\s+(?=(?:\x01\d+\x01\s*)*[A-Z\\(])", t)
        cur_ln, we_run = lines[0][0], 0
        for piece in pieces:
            m = re.match(r"\s*\x01(\d+)\x01", piece)
            start_ln = int(m.group(1)) if m else cur_ln
            marks = MARK.findall(piece)
            if marks:
                cur_ln = int(marks[-1])
            sent = " ".join(MARK.sub(" ", piece).split()).replace("\x02", ".")
            n = len(sent.split())
            if n < 3:
                continue
            lengths.append(n)
            if n > 30:
                L.add("info", "LG.6", f, start_ln, "%d-word sentence; consider splitting above ~30" % n, sent[:110])
            if re.match(r"We\b", sent):
                we_run += 1
                if we_run == 3 and profile != "formal":
                    L.add("info", "LG.13", f, start_ln, "3+ sentences in a row start with 'We'", sent[:110])
            else:
                we_run = 0
    if len(lengths) >= 20:
        avg = sum(lengths) / float(len(lengths))
        if avg > 22:
            L.add("info", "LG.6", "(paper)", 0, "average sentence length %.1f words; guideline ~15-20" % avg)


def check_abstract(L, rows):
    """ST.13 abstract hygiene and LG.15 judgmental words."""
    lines, start, inside = [], None, False
    for f, ln, s, raw in rows:
        if "\\begin{abstract}" in s:
            inside, start = True, (f, ln)
            s = s.split("\\begin{abstract}", 1)[1]
        if inside:
            if "\\end{abstract}" in s:
                lines.append((ln, s.split("\\end{abstract}", 1)[0]))
                break
            lines.append((ln, s))
    if not start:
        return
    f, ln = start
    body = " ".join(t for _, t in lines)
    words = len(clean_for_sentences(body).split())
    if words > 250:
        L.add("warn", "ST.13", f, ln, "abstract has %d words; common ranges are 150-250 (conference) and "
              "200-250 (journal); the venue limit decides" % words)
    cite_lines = [n for n, t in lines if "\\cite" in t]
    if cite_lines or "\\cite" in body:
        L.add("warn", "ST.13", f, cite_lines[0] if cite_lines else ln, "citation inside the abstract")
    judgmental = word_re(JUDGMENTAL)
    for n, t in lines:
        for m in judgmental.finditer(t):
            L.add("warn", "LG.15", f, n, "judgmental word '%s' in the abstract" % m.group(0))


def check_english_variant(L, prose):
    text = " ".join(re.sub(r"\\[A-Za-z]+", " ", r[2]) for r in prose).lower()  # drop macros (\\centering)
    ex_us, ex_uk = [], []
    for a, b in US_UK:
        if re.search(r"\b%s\w*" % a, text):
            ex_us.append(a)
        if re.search(r"\b%s\w*" % b, text):
            ex_uk.append(b)
    if ex_us and ex_uk:
        L.add("warn", "LG.14", "(paper)", 0, "mixed US (%s) and UK (%s) spellings; use one variant" %
              (", ".join(ex_us[:4]), ", ".join(ex_uk[:4])))


def check_integrity(L, rows, venue, anon):
    neg_vspace, in_doc, pending_vspace = 0, False, None
    for f, ln, s, raw in rows:
        if "\\begin{document}" in s:
            in_doc = True
        if re.search(r"\\(textcolor|color)\{white\}|\\fontsize\{0", s):
            L.add("error", "IN.5", f, ln, "white or zero-size text; hidden text can lead to desk rejection", raw)
        if INJECTION.search(raw):
            L.add("error", "IN.5", f, ln, "text addressed to reviewers or AI tools", raw)
        if venue == "conference" and TEMPLATE_CHANGES.search(s):
            L.add("warn", "LY.4", f, ln, "global layout change; never alter the venue template to save space", raw)
        if in_doc:
            neg_vspace += len(re.findall(r"\\vspace\*?\{\s*-", s))
            heading = re.search(r"\\(sub)*section\*?\s*[\[{]", s)
            if venue == "conference" and heading and (pending_vspace or re.search(r"\\vspace\*?\{\s*-", s[:heading.start()])):
                pf, pln, praw = pending_vspace or (f, ln, raw)
                L.add("warn", "LY.4", pf, pln, "negative \\vspace before a heading squeezes the template", praw)
            if s.strip():
                pending_vspace = (f, ln, raw) if re.fullmatch(r"\s*\\vspace\*?\{\s*-[^}]*\}\s*", s) else None
        if anon:
            for m in ANON.finditer(s):
                L.add("warn", "IN.10", f, ln, "possible identity leak for double-blind review: '%s'" % m.group(0), raw)
        if in_doc and re.search(r"\\\[|\\begin\{(equation|align|gather|multline)\*\}", s):
            L.add("info", "FM.8", f, ln, "unnumbered displayed equation", raw)
    if neg_vspace > 10:
        L.add("info", "LY.4", "(paper)", 0,
              "%d negative \\vspace in the body; local float tweaks only, and only if the venue allows" % neg_vspace)


def check_structure(L, rows):
    sections = []  # [name, file, line, n_subsections]
    for f, ln, s, raw in rows:
        if re.search(r"\\subsubsection\*?\{", s):
            L.add("warn", "ST.12", f, ln, "\\subsubsection used", raw)
        m = re.search(r"\\section\*?\{([^}]*)\}", s)
        if m:
            sections.append([m.group(1), f, ln, 0])
        if re.search(r"\\subsection\*?\{", s) and sections:
            sections[-1][3] += 1
        if re.search(r"\\appendix\b", s):
            sections.append(["<appendix>", f, ln, 0])
    for name, f, ln, n in sections:
        if n == 1:
            L.add("warn", "ST.12", f, ln, "section '%s' has exactly one subsection" % name)
    titles = [x[0].strip().lower() for x in sections]
    if "related work" in titles and "introduction" in titles:
        i = titles.index("related work")
        if i == titles.index("introduction") + 1:
            L.add("info", "CH.1", sections[i][1], sections[i][2],
                  "related work right after the introduction; for conference papers the default is before the conclusion")
    for name, f, ln, n in sections:
        if name.strip().lower() in ("conclusion", "conclusions"):
            L.add("info", "ST.10", f, ln, "make sure the conclusion goes beyond the abstract "
                  "(consider 'Conclusion and Discussion' for conference papers)")


def check_consistency(L, prose):
    text = "\n".join(r[2] for r in prose)
    words = Counter(w.lower() for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)+", text))
    plain = Counter(w.lower() for w in re.findall(r"[A-Za-z]+", text))
    for hy, c in sorted(words.items()):
        joined = hy.replace("-", "")
        if plain.get(joined):
            L.add("warn", "FM.1", "(paper)", 0, "both '%s' (%dx) and '%s' (%dx)" % (hy, c, joined, plain[joined]))
    spaced = Counter(re.findall(r"\b([A-Z][A-Za-z]*)[ ~](\d+(?:\.\d+)?)\b", text))
    for (name, num), c in sorted(spaced.items()):
        if re.search(r"\b%s-%s\b" % (re.escape(name), re.escape(num)), text) and name not in (
                "Table", "Figure", "Fig", "Section", "Sec", "Appendix", "Eq", "Equation", "Step", "Stage"):
            L.add("warn", "FM.1", "(paper)", 0, "both '%s %s' and '%s-%s'" % (name, num, name, num))
    math_nums = len(re.findall(r"\$\d+(\.\d+)?\$", text))
    plain_nums = len(re.findall(r"(?<![\$\w.])\d+\.\d+(?![\$\w])", text))
    if math_nums and plain_nums and min(math_nums, plain_nums) > 3:
        L.add("info", "FM.7", "(paper)", 0, "numbers in math mode (%d) and plain (%d); be consistent "
              "within the text and within tables" % (math_nums, plain_nums))


def check_floats(L, rows):
    labels, refs = {}, Counter()
    env = None
    for f, ln, s, raw in rows:
        m = re.search(r"\\begin\{(figure|table|wrapfigure|wraptable)\*?\}", s)
        if m:
            env = m.group(1)
        for m in re.finditer(r"\\begin\{tabular[x*]?\}(\{[^}]*\})?\s*\{([^}]*)\}", s):
            if "|" in m.group(2):
                L.add("warn", "FG.17", f, ln, "vertical lines in tabular spec {%s}" % m.group(2), raw)
        for m in re.finditer(r"\\label\{([^}]+)\}", s):
            labels[m.group(1)] = (f, ln, env)
        for m in re.finditer(r"\\(?:ref|cref|Cref|autoref|eqref|pageref|vref)\{([^}]+)\}", s):
            for k in m.group(1).split(","):
                refs[k.strip()] += 1
        cap = re.search(r"\\caption(?:of\{\w+\})?\{(.*)", s)
        if cap:
            words = re.findall(r"\b[A-Za-z]{4,}\b", cap.group(1))
            if len(words) >= 4 and sum(w[0].isupper() for w in words) / float(len(words)) > 0.6:
                L.add("warn", "FM.4", f, ln, "caption looks Title Cased; capitalize only the first word and proper nouns", raw)
        if re.search(r"\\end\{(figure|table|wrapfigure|wraptable)\*?\}", s):
            env = None
    for lab, (f, ln, e) in sorted(labels.items()):
        if e and refs[lab] == 0:
            L.add("warn", "FG.28", f, ln, "%s '%s' is never referenced in the text" % (e, lab))
    for k in sorted(refs):
        if k not in labels:
            L.add("error", "AX.4", "(paper)", 0, "\\ref to undefined label '%s'" % k)


def check_comments(L, rows):
    for f, ln, s, raw in rows:
        if re.search(r"\\commentstrue\b", s):
            L.add("warn", "SB.3", f, ln, "author comments are switched on (\\commentstrue)", raw)
    n = sum(1 for r in rows if r[3].lstrip().startswith("%") and len(r[3].strip()) > 1)
    if n > 30:
        L.add("info", "SB.3", "(paper)", 0, "%d commented-out lines; strip before arXiv (the source becomes public)" % n)


# ----------------------------------------------------------------- bib checks
def parse_bib(path):
    entries = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        etype, key = m.group(1).lower(), m.group(2)
        if etype in ("comment", "string", "preamble"):
            continue
        start = m.end()
        depth, i = 1, start
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        body = text[start:i - 1]
        fields = {}
        for fm in re.finditer(r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|\w+)", body):
            fields[fm.group(1).lower()] = fm.group(2).strip("{}\"").strip()
        line = text.count("\n", 0, m.start()) + 1
        entries.append((etype, key, fields, line))
    return entries


def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def check_bib(L, bibs, rows, venue="conference"):
    cited = []
    for f, ln, s, raw in rows:
        for m in re.finditer(r"\\(?:cite[pt]?|citeauthor|citeyear|nocite)\*?(?:\[[^\]]*\])*\{([^}]+)\}", s):
            keys = [k.strip() for k in m.group(1).split(",") if k.strip()]
            cited.append((f, ln, keys, raw))
    entries = []
    for b in bibs:
        entries += [(b,) + e for e in parse_bib(b)]
    keymap, titles = {}, defaultdict(list)
    for b, etype, key, fields, line in entries:
        if key in keymap:
            L.add("error", "CI.7", b, line, "duplicate key '%s'" % key)
        keymap[key] = (b, etype, fields, line)
        if fields.get("title"):
            titles[norm_title(fields["title"])].append(key)
        venue_str = " ".join(fields.get(x, "") for x in ("journal", "booktitle", "eprint", "archiveprefix", "publisher"))
        is_arxiv = "arxiv" in venue_str.lower() or "corr" in fields.get("journal", "").lower()
        for fld in ("pages", "volume", "number"):
            if fld in fields and not is_arxiv and venue == "conference":
                L.add("info", "CI.6", b, line, "'%s' has a %s field; conference style drops page and volume info" % (key, fld))
        if is_arxiv and etype != "article":
            L.add("warn", "CI.6", b, line, "'%s' is arXiv but typed @%s; use @article" % (key, etype))
        if is_arxiv:
            L.add("info", "CI.11", b, line, "'%s' is an arXiv entry; check for a published version" % key)
        bt = fields.get("booktitle", "")
        if venue == "conference" and etype == "inproceedings" and re.search(r"proceedings|conference on|international conference", bt, re.I):
            L.add("info", "CI.6", b, line, "'%s' booktitle '%s'; use the short venue name (e.g., CVPR)" % (key, bt[:50]))
        if etype == "article" and (re.search(r"conference|proceedings|workshop", fields.get("journal", ""), re.I)
                                   or (fields.get("booktitle") and not fields.get("journal"))):
            L.add("warn", "CI.6", b, line, "'%s' is a conference paper typed @article; use @inproceedings" % key)
        for req in ("title", "author", "year"):
            if req not in fields:
                L.add("warn", "CI.2", b, line, "'%s' has no %s field" % (key, req))
    for t, keys in sorted(titles.items()):
        if len(keys) > 1:
            L.add("error", "CI.7", "(bib)", 0, "same title under keys: %s" % ", ".join(keys))
    used = set()
    for f, ln, keys, raw in cited:
        used.update(keys)
        for k in keys:
            if bibs and k not in keymap:
                L.add("error", "CI.2", f, ln, "cited key '%s' not in the bib file" % k, raw)
        years = []
        for k in keys:
            y = keymap.get(k, (None, None, {}, None))[2].get("year", "")
            years.append(int(y) if y.isdigit() else None)
        ys = [y for y in years if y]
        if len(ys) > 1 and ys != sorted(ys):
            L.add("info", "CI.9", f, ln, "multiple citation not in time order (%s)" % ", ".join(map(str, ys)), raw)
    unused = sorted(k for k in keymap if k not in used)
    if unused and len(unused) <= 15:
        L.add("info", "CI.6", "(bib)", 0, "uncited entries (harmless with BibTeX): %s" % ", ".join(unused))
    elif unused:
        L.add("info", "CI.6", "(bib)", 0, "%d uncited entries" % len(unused))
    n = len(used)
    if n and n < 30:
        L.add("info", "CI.3", "(paper)", 0, "%d distinct references cited; below the usual reference points "
              "(see CI.3); judge by coverage" % n)


# ----------------------------------------------------------------------- main
def find_bibs(rows, tex_path):
    bibs, base = [], os.path.dirname(os.path.abspath(tex_path))
    for f, ln, s, raw in rows:
        for m in re.finditer(r"\\(?:bibliography|addbibresource)\{([^}]+)\}", s):
            for b in m.group(1).split(","):
                b = b.strip()
                p = os.path.join(base, b if b.endswith(".bib") else b + ".bib")
                if os.path.exists(p):
                    bibs.append(p)
    return bibs


def lint(path, bibs=None, venue="conference", anon=False, profile=None, plain=None):
    """Run all checks; return (findings, rows, bibs)."""
    L = Linter()
    if plain is None:
        plain = not path.lower().endswith(".tex")
    if plain:
        rows = load_plain(path)
        check_words(L, rows, profile, plain=True)
        return L.findings, rows, []
    rows = load_tex(path)
    if bibs is None:
        bibs = find_bibs(rows, path)
    check_tex(L, rows, profile, venue=venue, anon=anon)
    if bibs or any("\\cite" in r[2] for r in rows):
        check_bib(L, bibs, rows, venue=venue)
    return L.findings, rows, bibs


def print_text(findings, rows, bibs, args):
    order = {s: i for i, s in enumerate(SEVERITIES)}
    by_rule = defaultdict(list)
    for fd in findings:
        by_rule[fd[1]].append(fd)
    files = sorted({r[0] for r in rows})
    flags = [args.venue]
    if args.anon:
        flags.append("anon")
    if args.profile:
        flags.append("profile=" + args.profile)
    if args.plain:
        flags.append("plain")
    print("Paper lint %s: %s (%d file(s), %d bib; %s)" % (__version__, rel(args.file), len(files), len(bibs), ", ".join(flags)))
    c = Counter(f[0] for f in findings)
    print("  %d error, %d warn, %d info\n" % (c["error"], c["warn"], c["info"]))
    for rule in sorted(by_rule, key=lambda r: (min(order[f[0]] for f in by_rule[r]), r)):
        items = sorted(by_rule[rule], key=lambda x: (order[x[0]], x[2], x[3]))
        print("[%s] %d finding(s)" % (rule, len(items)))
        for sev, _, f, ln, msg, snip in items[:args.max]:
            loc = "%s:%d" % (rel(f), ln) if ln else f
            print("  %-5s %s  %s" % (sev, loc, msg))
            if snip:
                print("        | %s" % snip)
        if len(items) > args.max:
            print("  ... %d more" % (len(items) - args.max))
        print()
    if not findings:
        print("No findings. Continue with the reading checks in references/audit-checklist.md.")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="main .tex file (or a .md/.txt file with --plain)")
    ap.add_argument("--bib", nargs="*", default=None, help="bib files (default: from \\bibliography)")
    ap.add_argument("--venue", choices=["conference", "journal"], default="conference",
                    help="journal: keep page/volume bib fields and skip template-change checks")
    ap.add_argument("--anon", action="store_true", help="add double-blind anonymity checks")
    ap.add_argument("--profile", choices=["formal"], default=None,
                    help="turn on an optional style profile (formal: no first person, no long dashes, "
                         "no stock connectors, no 'supplementary' wording)")
    ap.add_argument("--plain", action="store_true", help="treat the file as Markdown/plain text (word checks only)")
    ap.add_argument("--max", type=int, default=25, help="max findings shown per rule (text format)")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--fail-on", choices=["error", "warn", "never"], default="error",
                    help="exit 1 if any finding has at least this severity (default: error)")
    ap.add_argument("--version", action="version", version="%(prog)s " + __version__)
    args = ap.parse_args(argv)

    if not os.path.exists(args.file):
        ap.exit(2, "not found: %s\n" % args.file)
    plain = True if args.plain else None
    findings, rows, bibs = lint(args.file, bibs=args.bib, venue=args.venue, anon=args.anon,
                                profile=args.profile, plain=plain)
    args.plain = bool(args.plain or not args.file.lower().endswith(".tex"))
    if args.format == "json":
        out = [{"severity": s, "rule": r, "file": rel(f) if ln else f, "line": ln, "message": m, "snippet": sn}
               for s, r, f, ln, m, sn in findings]
        json.dump({"version": __version__, "file": rel(args.file), "findings": out}, sys.stdout, indent=2)
        print()
    else:
        print_text(findings, rows, bibs, args)
    levels = {"error": ("error",), "warn": ("error", "warn"), "never": ()}[args.fail_on]
    return 1 if any(f[0] in levels for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
