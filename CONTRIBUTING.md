# Contributing

Thank you for helping improve this project. Corrections, new rules, venue
updates, platform guide updates, and linter fixes are all welcome.

## Ground rules

1. **Every rule needs a source.** Add a `source:` tag that names a published
   paper, an official venue document, or one of the sources in
   [`sources.md`](skill/research-paper-writing/references/sources.md). Add new
   sources to `sources.md` and [`references.bib`](references.bib) with a DOI,
   PMID, or URL that you have checked.
2. **Write in your own words.** Do not paste text from papers, guides, or
   venue pages. Short quotations need quotation marks and a citation.
3. **No invented facts.** Platform guides state what the official
   documentation says, with the date you checked it and the link. If you could
   not check something, say so instead of guessing.
4. **Keep rule IDs stable.** Add new rules at the end of their family. If a
   rule is removed, leave its ID unused rather than renumbering.
5. **Follow the guidance yourself.** Plain words, no hype, short sentences.
   The linter's word checks must pass on the README:
   `python3 skill/research-paper-writing/scripts/lint_paper.py README.md --plain`.

## Kinds of changes

- **Rules** (`references/*.md`): give the ID, the rule, the source tag, and,
  if the linter checks it, the **(lint)** marker. Update
  `audit-checklist.md` and, if relevant, the system prompts in `prompts/`.
- **Venue notes**: link the current call for papers or author guide in the
  pull request.
- **Platform guides** (`platforms/*.md`): update the "Checked on" date and the
  documentation links.
- **Linter** (`scripts/lint_paper.py`): standard library only, Python 3.8+.
  Add a test in `tests/` and, if needed, a planted issue in
  `examples/bad-paper/`. The good example must stay free of warnings.

## Before opening a pull request

```bash
python3 -m pytest -q                 # tests
python3 tools/check_links.py         # relative links (add --external to request web links)
python3 tools/build.py               # checks SKILL.md and builds dist/
```

Describe what changed and why, and link the sources you used. By
contributing, you agree that text is licensed under CC BY 4.0 and code under
the MIT License, as described in the README.

## Reporting problems

Open an issue with the rule ID or file, what is wrong, and a source for the
correction if you have one. For conduct concerns, see the
[Code of Conduct](CODE_OF_CONDUCT.md).
