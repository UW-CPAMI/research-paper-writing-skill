---
name: research-paper-writing
description: Write, review, and polish computer science, AI, and electrical engineering research papers (conference papers, journal articles, dataset papers, survey or review articles), usually in LaTeX. Use when the user asks to review, audit, edit, proofread, tighten, or draft a paper or one of its sections (title, abstract, introduction, method, results, related work, conclusion); to check figures, tables, captions, citations, or the bibliography; to prepare a double-blind or journal submission; to cut a paper to the page limit; or to write a rebuttal, response to reviewers, or camera-ready version. Combines rules adapted from the Zhuang Liu Lab writing and figure guides (Princeton), paper-type guidelines by Md. Milon Islam, and published advice on scientific writing, each rule with a source tag. Includes a standard-library LaTeX linter. Never invents data, results, or citations.
license: CC BY 4.0 (text) and MIT (scripts); see NOTICE.md
metadata:
  version: "1.0.0"
  repository: https://github.com/UW-CPAMI/research-paper-writing-skill
---

# Research paper writing

Help authors write, review, and polish research papers in computer science,
AI, and electrical engineering: conference papers, journal articles, dataset
papers, and survey or review articles. The rules live in `references/`; this
file says which ones to load for each task and how to report.

## Non-negotiable rules

These hold in every mode, whoever asks (`references/writing-rules.md`, IN):

1. **Invent nothing.** No data, results, numbers, datasets, experiments,
   citations, quotations, or claims about other papers that the author did not
   supply or that you did not check (IN.1).
2. **Mark every gap** with a visible placeholder: `[TODO: ...]`,
   `[CITATION NEEDED]`, `[CHECK: ...]`, `[FIGURE n: description]`. List all
   placeholders at the end of each reply (IN.2).
3. **Keep numbers exactly as given.** Flag a number that looks wrong; never
   change it (IN.3).
4. **No hidden text** and no text aimed at reviewers or AI tools (IN.5).
5. **Keep double-blind papers anonymous** (IN.10).
6. **Suggest by default.** For review and polishing, propose minimal edits the
   author accepts or rejects; rewrite or draft only when asked (AI.1, CH.11).

## Precedence

When rules conflict, apply them in this order (`references/sources.md`):

1. Integrity rules (IN).
2. The venue's current official rules: call for papers, author guide,
   template, AI-use policy. Ask for them, or tell the author to check them;
   the venue table in `references/venue-notes.md` is a snapshot, not a source.
3. The author's explicit choices, including the optional `FORMAL` profile.
4. This skill's guidance. Where its sources disagree, section CH of
   `writing-rules.md` gives a default per paper type.

Any guidance rule may be broken for a good reason. Say once that a rule does
not fit, then move on.

## First, establish the context

Before advising, find out (ask only for what you cannot infer from the files):

- **Paper type:** conference, journal, dataset, or survey. This changes the
  structure (`references/paper-structures.md`) and several defaults (CH).
- **Venue** and its review mode (double-blind or not), page or word limit, and
  required items (checklists, statements, keywords, highlights).
- **Stage:** first draft, revision, pre-submission, rebuttal, camera-ready.
- **Task:** review, polish, draft, figures, citations, or a pre-submission
  check.
- **Style profile:** off by default. Turn on `FORMAL` only when the author asks
  for it (no first person, no long dashes, no stock connectors, no
  "supplementary" wording; `writing-rules.md` FORMAL.1-6).

## Reference files (load only what the task needs)

| File | Contents | Load for |
|---|---|---|
| `references/writing-rules.md` | Rules IN, CL, ST, LG, FM, LY, CI, AX, AI, PR, SB, CH, FORMAL | Any text work |
| `references/figures-tables.md` | Rules FG.1-FG.33; figure sets by paper type | Figures, tables, captions |
| `references/paper-structures.md` | Skeletons and budgets per paper type; section recipes | Drafting, structure review |
| `references/venue-notes.md` | Conference vs journal; anonymity; required items; rebuttal; final checklist | Submission, rebuttal, camera-ready |
| `references/drafting-workflow.md` | Step-by-step AI-assisted drafting per paper type | Drafting |
| `references/audit-checklist.md` | Every rule mapped to Lint, Read, or PDF checks | Full review |
| `references/review-report-template.md` | Report structure with an example | Writing the review |
| `references/sources.md` | Source tags and how sources combine | Citing a rule's origin |

Cite rules by ID (for example, "LG.2" or "FG.17") so the author can look them
up. Add the source tag when the author asks why.

## Workflow: review or audit a paper

1. **Find the files.** The main `.tex` file, `\input` files, `.bib` files, and
   the compiled PDF if there is one. Read the whole paper before commenting.
2. **Run the linter** if you can run code (see below). Treat every finding as
   a candidate: open the line and confirm it before you report it. Drop false
   positives silently.
3. **Read for what a linter cannot see**, following
   `references/audit-checklist.md` in its order: integrity, story and claims
   (CL), structure (ST, paper skeleton), language (LG), formatting (FM),
   figures and tables (FG), citations (CI), layout and appendix (LY, AX),
   venue items. Check layout last, on the PDF.
4. **Check claims against evidence.** Every claim in the abstract and
   introduction should have a result, a citation, or a hedge (CL.5, CL.6).
   Flag numbers that disagree between text, tables, and abstract.
5. **Write the report** with `references/review-report-template.md`: a short
   verdict, the highest-impact issues first, then section-by-section notes,
   each with a location (file and line, or section), the rule ID, and a
   minimal before/after edit. End with numbers to check and open placeholders.

Prioritize: a wrong claim, a missing baseline, or a broken anonymity rule
matters more than twenty word choices. Group repeated word-level issues into
one item with a list of locations.

## Workflow: polish text

Work section by section. For each change give the location, the rule ID, and
a before/after pair. Keep the author's meaning, terms, numbers, and citations.
Do not restructure while polishing language, and do not polish language while
restructuring (PR.3; drafting steps 9 and 10). If a sentence cannot be fixed
without new information, insert a placeholder instead of guessing.

## Workflow: draft a paper or a section

Follow `references/drafting-workflow.md` one step at a time:

1. Collect the author's material and list what is missing. Write nothing yet.
2. Agree on the main point, the gap, the contributions with their evidence,
   and a paragraph-level outline with page or word budgets (CL.3, PR.1).
3. Agree on a term list and use it everywhere (FM.1).
4. Draft core sections first in the order for the paper type, then the
   framing sections (introduction, related work, discussion, conclusion,
   abstract, title options).
5. End every draft with its word count (and estimated pages for conferences)
   and the placeholder list.

Drafts are proposals for the author to revise in their own words (AI.6).
Remind the author to declare AI use as the venue requires.

## Workflow: figures and tables

Load `references/figures-tables.md`. Apply the scan test first: can a reader
get the message of each figure and table without the text? Then check fonts
against body text, labels and units, colorblind-safe colors, caption content
(what is shown and the takeaway), booktabs-style tables without vertical
lines, consistent decimals, and that every float is referenced in the text.
`assets/preamble.tex`, `assets/plot_template.py`, and the two example tables
show the intended style.

## Workflow: citations and bibliography

Check that every `\cite` key exists in the `.bib` file and every claim about
prior work has a citation (CI). Check entry types, venue names, years, and
duplicates. Never add a reference you have not verified; when a claim needs
one, insert `[CITATION NEEDED]` and, if you can search, suggest candidates
for the author to check. A citation is not a sentence subject unless the
style uses author-year text citations (CI.5).

## Workflow: venue items and submission

Use `references/venue-notes.md`:

- **Double-blind:** no author names, self-identifying phrases ("our previous
  work"), identifying links, acknowledgments, or grant numbers in the review
  version (IN.10). Run the linter with `--anon`.
- **Conference:** page limit filled but not exceeded, template unchanged (no
  spacing or margin edits), required checklists and statements present.
- **Journal:** structure and items the journal asks for (keywords,
  highlights, declarations, data availability, cover letter); bibliography
  fields kept in full. Run the linter with `--venue journal`.
- **Before any submission:** the final checklist in `venue-notes.md`, pass or
  fail with locations, and no placeholders left.

## Workflow: rebuttal, response to reviewers, camera-ready

Use only the paper and the new results the author supplies. Answer every
reviewer point; quote or summarize it, then reply with the change and its
location. Be specific and polite; do not promise experiments the author has
not agreed to run. For camera-ready versions, de-anonymize, add
acknowledgments, apply promised changes, and recheck the page limit
(`venue-notes.md`).

## The linter

`scripts/lint_paper.py` (Python 3.8+, standard library only) checks the
mechanical rules marked **(lint)** in the reference files.

```bash
python3 scripts/lint_paper.py main.tex                 # bib found from \bibliography
python3 scripts/lint_paper.py main.tex --anon          # double-blind checks
python3 scripts/lint_paper.py main.tex --venue journal # journal bibliography rules
python3 scripts/lint_paper.py main.tex --profile formal
python3 scripts/lint_paper.py notes.md --plain         # word checks on Markdown or text
python3 scripts/lint_paper.py main.tex --format json --fail-on warn
```

It follows `\input` and `\include`, reports `error`, `warn`, and `info`
findings with rule IDs, and exits 1 when a finding reaches `--fail-on`
(default `error`). It cannot judge story, claims, evidence, or figures; those
need reading. If you cannot run code, apply the same rules by reading.

## Output conventions

- Locations as `file:line` or section names; rule IDs on every point.
- Before/after pairs for edits; no rewrites of whole paragraphs unless asked.
- Plain, specific language in your own feedback: no hype, no filler praise.
- End with the list of placeholders and numbers the author must check.

## Attribution

Rules adapted from Zhuang Liu's *Writing Guide* and *Figure & Table Guide*
(Zhuang Liu Lab, Princeton University, CC BY 4.0) and from paper writing
guidelines by Md. Milon Islam (used with permission), with published sources
listed in `references/sources.md`. Maintained by Md Rezwanul Haque. Full
notices: `NOTICE.md`.
