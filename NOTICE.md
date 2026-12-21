# Notices and attribution

This repository combines original work with material adapted from other
sources. This file lists each source, its license, and what was changed.

## Licenses in this repository

- **Text and guidance** (Markdown files, prompts, rule texts, examples):
  [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0).
- **Code** (`skill/research-paper-writing/scripts/`, `tools/`, `tests/`,
  `skill/research-paper-writing/assets/plot_template.py`):
  [MIT License](LICENSE-CODE).

## Zhuang Liu Lab guides (Princeton University)

The skill adapts two guides by Zhuang Liu, Zhuang Liu Lab, Princeton
University, both licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):

| Guide | Repository | Version used |
|---|---|---|
| *Writing Guide* | https://github.com/zlab-princeton-internal/writing-guide | commit `a5977531beadef318079e446663279f99b07744d` (2026-12-19) |
| *Figure & Table Guide* | https://github.com/zlab-princeton-internal/figure-guide | commit `fe165c7f57435746b57cd152ecc771f93e936ebd` (2026-12-19) |

**Changes made.** The rules were reworded, merged with other sources, renumbered
into this repository's rule families (IN, CL, ST, LG, FM, LY, CI, AX, AI, PR,
SB, CH, FG), and tagged with the original rule IDs (`PW <id>`, `PF <section>`)
so readers can trace each rule. Some rules were generalized from conference
papers to journal, dataset, and survey papers, and conflicts with other sources
are resolved in section CH of `writing-rules.md`. Several mechanical rules are
implemented as checks in `scripts/lint_paper.py`.

**Files copied from the guides:**

- `skill/research-paper-writing/assets/example_good_table.tex` and
  `example_bad_table.tex`: copied unchanged from `figure-guide/examples/`
  except for an attribution comment at the top.
- `skill/research-paper-writing/assets/preamble.tex`: LaTeX snippets collected
  from the writing guide (microtype, xspace method macro, citation link colors)
  and the figure guide (table macros), with comments added.

The guides state that others are welcome to adopt or adapt them. This
repository is not affiliated with or endorsed by Princeton University or the
Zhuang Liu Lab.

## Paper writing guidelines by Md. Milon Islam

The paper-type guidance (conference, journal, dataset, and survey papers) and
the step-by-step AI drafting workflow adapt the following documents by
Md. Milon Islam, version 1.0, October 2026, used with the author's permission:

- *Conference Paper Writing Guideline* (`MI-C`)
- *Journal Paper Writing Guideline*, original research article (`MI-J`)
- *Dataset Paper Writing Guideline* (`MI-D`)
- *Survey Paper Writing Guideline* (`MI-S`)
- Prompt sheets for writing each paper type with an AI tool (`MI-PS`)

**Changes made.** The content was rewritten in this repository's own words,
condensed, split into rules with IDs, combined with the other sources, and
tagged (`MI-C`, `MI-J`, `MI-D`, `MI-S`, `MI-PS`). The venue table taken from
`MI-C` is marked in `venue-notes.md` as a snapshot that must be checked
against each venue's current call for papers. The original documents are not
distributed in this repository.

## Published sources

The rules also draw on published articles on scientific writing, cited where
used (source tags `Mensh2017`, `Drake2025`, `Kallestinova2011`, `Ecarnot2015`,
`NRBioeng2024`, `Gulpinar2013`). No text from these articles is reproduced.
Full references: [`references.bib`](references.bib) and
[`skill/research-paper-writing/references/sources.md`](skill/research-paper-writing/references/sources.md).

## Examples

`examples/good-paper/` and `examples/bad-paper/` are fictional papers written
for this repository to demonstrate the linter. Their methods, results, and
numbers are invented and labeled as such. The bibliography of the good paper
contains real, verified references; the bad paper's bibliography contains
deliberate errors and one fictional entry for testing.

## Trademarks and affiliation

Names of products and services (Claude, ChatGPT, Gemini, Perplexity, DeepSeek,
Groq, GitHub Copilot, and others) belong to their owners and are used only to
describe compatibility. This project is a resource of the CPAMI Lab
(Centre for Pattern Analysis and Machine Intelligence). It is not an official
publication of, or endorsed by, the University of Waterloo.
