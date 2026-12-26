# research-paper-writing-skill

An Agent Skill, portable prompts, and a LaTeX linter for writing, reviewing,
and polishing research papers in computer science, AI, and electrical
engineering: conference papers, journal articles, dataset papers, and survey
or review articles.

[![CI](https://github.com/UW-CPAMI/research-paper-writing-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/UW-CPAMI/research-paper-writing-skill/actions/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/UW-CPAMI/research-paper-writing-skill)](https://github.com/UW-CPAMI/research-paper-writing-skill/releases/latest)
[![Text: CC BY 4.0](https://img.shields.io/badge/text-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE-CODE)
![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)
[![Downloads](https://img.shields.io/github/downloads/UW-CPAMI/research-paper-writing-skill/total?label=downloads)](https://github.com/UW-CPAMI/research-paper-writing-skill/releases)
[![GitHub stars](https://img.shields.io/github/stars/UW-CPAMI/research-paper-writing-skill?style=flat)](https://github.com/UW-CPAMI/research-paper-writing-skill/stargazers)
[![Listed in Awesome AI Plugins](https://awesome.re/mentioned-badge.svg)](https://github.com/hashgraph-online/awesome-ai-plugins#agent-skills)

## People

| Person | Role in this project |
|---|---|
| **Md. Milon Islam, Ph.D.**<br>Assistant Professor, Department of Computer Science and Engineering<br>Khulna University of Engineering & Technology (KUET), Khulna 9203, Bangladesh<br>Email: milonislam@cse.kuet.ac.bd · [Google Scholar](https://scholar.google.com/citations?user=ABC_LOAAAAAJ&hl=en) | Main planner of the project and author of the conference, journal, dataset, and survey paper guidelines that it adapts |
| **Md Rezwanul Haque**<br>PhD student, Electrical and Computer Engineering, University of Waterloo<br>Graduate researcher, CPAMI Lab<br>[rezwan.xyz](https://rezwan.xyz) · [GitHub @rezwanh001](https://github.com/rezwanh001) | Developer and maintainer: skill, rules, linter, prompts, and platform guides |
| **Prof. Zhou Wang**<br>Professor and Tier 1 Canada Research Chair, Department of Electrical and Computer Engineering, University of Waterloo<br>Director, [Waterloo Image and Vision Computing (IVC) Lab](https://ivc.uwaterloo.ca/)<br>[University profile](https://uwaterloo.ca/electrical-computer-engineering/profile/z70wang) · [Homepage](https://ece.uwaterloo.ca/~z70wang/) | Professor, University of Waterloo |
| **Prof. Fakhreddine (Fakhri) Karray**<br>Professor of Machine Learning, Mohamed bin Zayed University of Artificial Intelligence (MBZUAI)<br>Professor Emeritus, Department of Electrical and Computer Engineering, University of Waterloo<br>[MBZUAI profile](https://mbzuai.ac.ae/academics/faculty-directory/fakhreddine-fakhri-karray) · [University of Waterloo profile](https://uwaterloo.ca/electrical-computer-engineering/profile/karray) | Professor, MBZUAI and University of Waterloo |

Developed at the [CPAMI Lab](https://uwaterloo.ca/centre-pattern-analysis-machine-intelligence/)
(Centre for Pattern Analysis and Machine Intelligence), University of
Waterloo, as a lab resource for students and researchers writing papers.

---

## What it does

- **Review and audit** a paper against more than 150 rules, each with an ID and a
  source, and report issues by priority with minimal before/after edits.
- **Polish** sections as suggestions you accept or reject; your numbers,
  terms, and citations stay unchanged.
- **Draft** step by step when asked: plan, term list, core sections, framing
  sections, with gaps marked as placeholders instead of invented content.
- **Check figures and tables**: readability, captions, table style, and
  whether every float is referenced.
- **Check citations and the bibliography**: undefined or duplicate keys,
  entry types, arXiv versions of published papers, venue-name style.
- **Prepare submissions**: double-blind anonymity, template changes, required
  items, and a final checklist, for conferences and journals.
- **After review**: rebuttals, responses to reviewers, camera-ready and
  revised versions.

The skill never invents data, results, or citations. Where information is
missing, it inserts `[TODO]`, `[CITATION NEEDED]`, or `[CHECK]` and lists them.

## Install it

Pick your tool. Each guide below takes about two minutes, and every platform
has a fuller page under [`platforms/`](platforms/) with the date it was
checked and links to the official documentation.

| You use | What you do | Full guide |
|---|---|---|
| 💬 **Claude** (claude.ai, desktop, mobile) | Upload the ZIP under **Customize > Skills** | [Step by step](#-claude-on-the-web) · [claude.md](platforms/claude.md) |
| 💻 **Claude Code** (VS Code, terminal) | Install the plugin with two commands, or link the skill folder into `~/.claude/skills/` | [Step by step](#-claude-code-in-vs-code) · [claude.md](platforms/claude.md#claude-code) |
| ✨ **Gemini** | Upload the ZIP under **Customize > Skills > Create > Upload** | [Step by step](#-gemini-on-the-web) · [gemini.md](platforms/gemini.md) |
| 🤖 **ChatGPT** | A Project with the full prompt and reference files; or upload the skill (Business, Enterprise, Edu) | [chatgpt.md](platforms/chatgpt.md) |
| 🔎 **Perplexity** | Upload the skill, or a Project with the compact prompt | [perplexity.md](platforms/perplexity.md) |
| 🐋 **DeepSeek** | The full prompt as the `system` message (API), or paste it in a chat | [deepseek.md](platforms/deepseek.md) |
| ⚡ **Groq** | The full prompt in the Playground's System field or the API | [groq.md](platforms/groq.md) |
| 🧩 **Copilot, Codex, other agents** | Copy the skill folder to `.github/skills/` or `.agents/skills/`, or point `AGENTS.md` at it | [other-agents.md](platforms/other-agents.md) |
| 📝 **No AI tool** | The linter and the audit checklist | [manual.md](platforms/manual.md) |

### 💬 Claude on the web

You need a Claude account on any plan, with code execution turned on.

1. **Download the skill.** Get `research-paper-writing.zip` from the
   [latest release](https://github.com/UW-CPAMI/research-paper-writing-skill/releases/latest).
   Keep it zipped.
2. **Turn on code execution.** Open **Settings > Capabilities** and switch on
   **Code execution and file creation**. On a Team or Enterprise plan, an
   owner turns on skills for the organization.
3. **Open the skills page.** In the sidebar, go to **Customize > Skills**.
4. **Remove an older version, if you have one.** If you uploaded an earlier
   paper-writing skill, open its **⋯** menu and delete it, so that Claude does
   not have two skills competing for the same requests.
5. **Upload.** Click **+**, choose **Upload a skill**, and select the ZIP.
6. **Check that it is on.** `research-paper-writing` now appears in the list
   with its switch on.
7. **Try it.** Start a new chat, attach your `main.tex` (or a PDF), and ask:

   > Review this paper for a double-blind conference submission.

### 💻 Claude Code in VS Code

Claude Code reads skills from a folder, so there is no ZIP to upload.

**Quickest: install it as a plugin.** Type these two commands in Claude Code:

```text
/plugin marketplace add UW-CPAMI/research-paper-writing-skill
/plugin install research-paper-writing@uw-cpami
```

The skill is then listed in `/skills` as
`research-paper-writing:research-paper-writing`. Run
`/plugin marketplace update uw-cpami` later to get new versions.

**Or link the folder yourself.** These are the exact steps used to install
the skill in the Claude Code extension for VS Code; they work the same in the
terminal. Use one way or the other: with both, the skill is listed twice.

1. **Get the repository** (any folder you like):

   ```bash
   git clone https://github.com/UW-CPAMI/research-paper-writing-skill.git
   cd research-paper-writing-skill
   ```

2. **Install the skill for all your projects.** A symbolic link keeps it up to
   date: a later `git pull` updates the skill too.

   ```bash
   mkdir -p ~/.claude/skills
   ln -s "$PWD/skill/research-paper-writing" ~/.claude/skills/research-paper-writing
   ```

   Prefer a plain copy? Use
   `cp -r skill/research-paper-writing ~/.claude/skills/` instead. To share
   the skill with co-authors of one paper, copy it into that project's
   `.claude/skills/` folder and commit it.
3. **Open Claude Code.** In VS Code, click the Claude icon in the sidebar (or
   run `claude` in a terminal).
4. **Check the list.** Type `/skills`. You should see
   `✔ research-paper-writing`. If it is missing, type `/reload-skills`.
5. **Use it.** Type `/research-paper-writing`, or just ask in plain words:

   > Audit main.tex for a journal submission and run the linter.

   Claude Code can read your whole LaTeX project, run the linter, and compile
   the PDF, so this is the most complete way to use the skill.

**Replacing an older skill.** Skills you uploaded to claude.ai also appear in
Claude Code, marked "claude.ai sync". To retire an old one (for example, an
earlier `paper-writing-guide`), delete it on claude.ai under
**Customize > Skills**. Deleting its local copy is not enough, because the
next sync brings it back. If you install this skill both on claude.ai and as
a local folder, it is listed twice; keep one of them.

### ✨ Gemini on the web

You need a personal Google account (18 or over). Work and school accounts may
not have skills yet.

1. **Download the skill.** Get `research-paper-writing.zip` from the
   [latest release](https://github.com/UW-CPAMI/research-paper-writing-skill/releases/latest).
2. **Open the skills page.** At gemini.google.com, go to
   **Customize > Skills**.
3. **Upload.** Click **Create**, then **Upload**, and select the ZIP.
4. **Check that it is active,** then start a chat, attach your paper, and
   ask for a review.

Using ChatGPT, Perplexity, or another tool? Follow its guide in the table
above.

### 📸 Screenshots

Screenshots for each of these steps are on the way. The list of planned
images is in [`docs/screenshots/`](docs/screenshots/README.md), and
contributions are welcome.

## The linter

[`lint_paper.py`](skill/research-paper-writing/scripts/lint_paper.py) checks
the mechanical rules. It needs only Python 3.8 or newer, with nothing to
install, and it follows `\input` and `\include` and finds your `.bib` files.

```bash
python3 skill/research-paper-writing/scripts/lint_paper.py path/to/main.tex --anon
```

Excerpt of its output on the [flawed example paper](examples/bad-paper/main.tex):

```text
Paper lint 1.0.0: main.tex (1 file(s), 1 bib; conference, anon)
  6 error, 37 warn, 10 info

[AX.4] 1 finding(s)
  error (paper)  \ref to undefined label 'fig:missing'

[CI.2] 2 finding(s)
  error main.tex:43  cited key 'arxivpaper2023' not in the bib file

[CI.5] 1 finding(s)
  warn  main.tex:41  \citep used as sentence subject; use \citet

[IN.10] 4 finding(s)
  warn  main.tex:32  possible identity leak for double-blind review: 'our previous work'
```

| Option | Effect |
|---|---|
| `--anon` | Double-blind checks |
| `--venue journal` | Journal bibliography rules; no conference template checks |
| `--profile formal` | Optional strict style (no first person, no long dashes, no stock connectors) |
| `--format json` | Machine-readable output |
| `--fail-on error\|warn\|never` | Exit status for CI (default: `error`) |
| `--plain` | Word checks on Markdown or text files |

Rule families checked: integrity (IN), structure (ST), language (LG),
formatting (FM), layout (LY), citations and bibliography (CI), appendix (AX),
submission hygiene (SB), figures and tables (FG), and the optional FORMAL
profile. Every finding is a candidate to confirm by reading. Story, claims,
and evidence need a human or an assistant; the linter cannot judge them.

## How the guidance is organized

```text
skill/research-paper-writing/
├── SKILL.md                    workflows: review, polish, draft, figures, citations, submission, rebuttal
├── references/
│   ├── writing-rules.md        IN, CL, ST, LG, FM, LY, CI, AX, AI, PR, SB, CH, FORMAL
│   ├── figures-tables.md       FG.1-FG.33
│   ├── paper-structures.md     skeletons and budgets per paper type
│   ├── venue-notes.md          conference vs journal, anonymity, required items, final checklist
│   ├── drafting-workflow.md    step-by-step AI-assisted drafting
│   ├── audit-checklist.md      every rule mapped to Lint, Read, or PDF checks
│   ├── review-report-template.md
│   └── sources.md              source tags and how sources combine
├── scripts/lint_paper.py
├── assets/                     LaTeX preamble, plot template, example tables
├── LICENSE                     MIT for code, CC BY 4.0 for text (full texts)
├── NOTICE.md                   attribution for adapted material
└── SECURITY.md                 what the skill can do on your computer; how to report a problem
prompts/                        system prompts (full and compact) and copy-paste prompts
platforms/                      setup guides
examples/                       a clean paper, a flawed paper, and a sample review
```

Every rule carries a source tag, such as `PW L.2` (Princeton writing guide),
`MI-J` (journal guideline by Md. Milon Islam), or `Mensh2017 R5`. When rules
conflict, this order applies:

1. **Integrity rules** (no invented content, no hidden text, anonymity).
2. **The venue's current official rules** (call for papers, author guide,
   template, AI policy).
3. **The author's explicit choices**, including the optional FORMAL profile.
4. **This guidance.** Where sources disagree, section CH of
   `writing-rules.md` gives a default per paper type.

## References

The guidance draws on these published articles, cited in the rules where used
(BibTeX: [`references.bib`](references.bib)):

- B. Mensh and K. Kording, "Ten simple rules for structuring papers," *PLOS
  Computational Biology* 13(9):e1005619, 2017.
  [doi:10.1371/journal.pcbi.1005619](https://doi.org/10.1371/journal.pcbi.1005619)
- J. M. Drake and B. A. Han, "How to write a scientific paper in fifteen
  steps," *PLOS Computational Biology* 21(9):e1013505, 2025.
  [doi:10.1371/journal.pcbi.1013505](https://doi.org/10.1371/journal.pcbi.1013505)
- E. D. Kallestinova, "How to write your first research paper," *Yale Journal
  of Biology and Medicine* 84(3):181-190, 2011.
  [PMC3178846](https://pmc.ncbi.nlm.nih.gov/articles/PMC3178846/)
- F. Ecarnot, M.-F. Seronde, R. Chopard, F. Schiele, and N. Meneveau,
  "Writing a scientific article: A step-by-step guide for beginners,"
  *European Geriatric Medicine* 6(6):573-579, 2015.
  [doi:10.1016/j.eurger.2015.08.005](https://doi.org/10.1016/j.eurger.2015.08.005)
- "How to write an excellent Review article," editorial, *Nature Reviews
  Bioengineering* 2:907, 2024.
  [doi:10.1038/s44222-024-00256-4](https://doi.org/10.1038/s44222-024-00256-4)
- Ö. Gülpınar and A. G. Güçlü, "How to write a review article?," *Turkish
  Journal of Urology* 39(Suppl 1):44-48, 2013.
  [doi:10.5152/tud.2013.054](https://doi.org/10.5152/tud.2013.054)

## Acknowledgments

- **Md. Milon Islam** planned this project and wrote the conference,
  journal, dataset, and survey paper writing guidelines and the AI prompt
  sheets that the paper-type structures and the drafting workflow adapt,
  used with his permission.
- **Prof. Zhou Wang** (University of Waterloo) and **Prof. Fakhri Karray**
  (MBZUAI and University of Waterloo), for their guidance of the research
  from which this resource grew.
- **Zhuang Liu Lab, Princeton University.** Much of the core guidance adapts
  Zhuang Liu's [*Writing Guide*](https://github.com/zlab-princeton-internal/writing-guide)
  and [*Figure & Table Guide*](https://github.com/zlab-princeton-internal/figure-guide),
  both licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  This repository rewords their rules, merges them with other sources,
  renumbers them, and tags each with its original ID; two example tables are
  copied unchanged. The rules originated with those guides, not with this
  project. Details: [NOTICE.md](NOTICE.md).
- The authors of the articles listed under [References](#references).

## Usage

<a href="https://github.com/UW-CPAMI/research-paper-writing-skill/blob/metrics/usage.svg">
  <img src="https://raw.githubusercontent.com/UW-CPAMI/research-paper-writing-skill/metrics/usage.svg" alt="Usage chart: release downloads, GitHub stars, unique visitors per day, and unique cloners per day, updated daily" width="880">
</a>

The chart is redrawn every day by the
[Usage metrics workflow](.github/workflows/metrics.yml) from GitHub's own
counts: release downloads, stars, and the repository's traffic. The skill and
the linter collect nothing from the people who use them. The daily figures
are kept on the [`metrics` branch](https://github.com/UW-CPAMI/research-paper-writing-skill/tree/metrics).

If the skill helped your paper, a star helps others find it.

## How to cite

If this project helps your work, please cite it (see
[`CITATION.cff`](CITATION.cff)):

```bibtex
@software{islam2026researchpaperwriting,
  author  = {Islam, Md. Milon and Haque, Md Rezwanul and Wang, Zhou and Karray, Fakhri},
  title   = {research-paper-writing-skill: An Agent Skill, Prompts, and Linter for Writing Research Papers},
  year    = {2026},
  version = {1.0.0},
  url     = {https://github.com/UW-CPAMI/research-paper-writing-skill}
}
```

Please also credit the sources above when you reuse their rules.

## License

- Text, rules, prompts, and examples: [CC BY 4.0](LICENSE).
- Code (`scripts/`, `tools/`, `tests/`, `assets/plot_template.py`):
  [MIT](LICENSE-CODE).

Attribution and the list of changes to adapted material are in
[NOTICE.md](NOTICE.md).

## Contributing

Corrections, new rules with a cited source, venue updates, and platform guide
updates are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md). The changelog is in
[CHANGELOG.md](CHANGELOG.md).
