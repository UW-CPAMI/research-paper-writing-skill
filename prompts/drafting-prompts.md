# Prompts for reviewing and drafting papers

Copy-paste prompts for any chat assistant (Claude, ChatGPT, Gemini,
Perplexity, DeepSeek, Groq, and others). They work best when the assistant
also has one of the system prompts in this folder, or the skill itself,
loaded.

Replace everything in `[brackets]`. Send **one prompt per message**: long
combined requests make assistants skip rules. The drafting sequence adapts the
AI prompt sheets by Md. Milon Islam (`MI-PS`), rewritten for this project.

**Contents.** [Review and polish](#review-and-polish) ·
[Drafting: shared start](#drafting-shared-start) ·
[Core sections by paper type](#core-sections-by-paper-type) ·
[Framing sections](#framing-sections) ·
[Required items and length](#required-items-and-length) ·
[Revision and checks](#revision-and-checks) ·
[After review](#after-review) · [Tips](#tips)

---

## Review and polish

These are the default uses. The assistant suggests; you decide.

**R1. Full review**

```text
Review the attached paper. It is a [conference / journal / dataset / survey]
paper for [venue], [double-blind / single-blind], limit [n pages / n words].
Read the whole paper first. Then report, highest-impact issues first:
claims and evidence, structure, language, figures and tables, citations,
layout, and venue items. For each issue give the location, the rule ID, and a
minimal before/after edit. Do not rewrite whole paragraphs. Do not change any
number; flag numbers that look inconsistent. End with the numbers I should
check and any placeholders.
```

**R2. Polish one section**

```text
Polish the [section name] below. Suggestions only: for each change give the
sentence, the rule ID, and a before/after pair. Keep my meaning, terms,
numbers, and citations. Do not restructure the section.
[paste section]
```

**R3. Claims check**

```text
List every claim in the abstract and introduction. For each one, say where
the paper supports it (table, figure, section, or citation), or mark it
[UNSUPPORTED] and suggest a hedge or the evidence needed.
```

**R4. Figures and tables**

```text
Check every figure and table against the figure and table rules: can a reader
get the message without the text, are fonts readable, do captions open with
the message, are tables free of vertical lines, is only the best result per
column bold, and is every float referenced in order? Give locations and
rule IDs.
```

**R5. Bibliography**

```text
Check the attached .bib file and the citations in the paper: duplicates,
keys cited but missing, wrong entry types, missing years, arXiv entries that
have a published version, and venue-name style for a [conference / journal].
Do not invent corrections; mark anything you cannot confirm with [CHECK].
```

If you can run code, run the linter first and paste its output:
`python3 lint_paper.py main.tex --anon` (see the main README).

---

## Drafting: shared start

**D1. Start the session** (send once, with your material attached)

```text
I am writing a [conference / journal / dataset / survey] paper for [venue
and year]. Its author guide is [link]; the limit is [n pages / n words];
the official template is [attached / link]. Attached is my material:
[method notes, result tables or CSV files, figures, references as BibTeX,
earlier drafts]. Read everything. Then list (a) the information you still
need from me and (b) every item this venue requires. Do not write any part
of the paper yet.
```

**D2. Plan** (no full paragraphs)

```text
Based on my material, propose: (1) the main point of the paper in one
sentence; (2) the gap or conflict it resolves; (3) 3-4 contributions, each
tied to the experiment or analysis that supports it; (4) an outline with one
line per paragraph and a [page / word] budget per section that fits the
limit; (5) the figures and tables, and what goes to the appendix. Do not
write full paragraphs. I will approve or change this plan first.
```

For a survey, send D2-S instead, after the extraction table (C-S1 below):

```text
Based on my material and the extraction table, propose: (1) the angle and
the take-home message in one sentence each; (2) the scope and time range;
(3) 3-5 research questions; (4) a taxonomy with its grouping criterion, the
categories, and the papers in each; (5) an outline with one line per
paragraph and word counts. No full paragraphs yet.
```

**D3. Term list**

```text
Make a term list from my material: method and module names, dataset, split,
label, and metric names, abbreviations, and the main symbols with their
meaning. Use exactly these terms in every section, figure, and table. Show
me the list for approval.
```

**D4. Standard ending** (paste wherever a prompt says `[Standard ending]`)

```text
Follow the rules for this section type and paper type. Write LaTeX for the
official template. Use only my material and the approved term list. Keep
my numbers exactly as given. [Keep the text anonymous.] Mark gaps with
[TODO: ...], [CITATION NEEDED], [CHECK: ...], or [FIGURE n: ...]. At the
end, give the word count[, the estimated length in pages,] and the list of
placeholders.
```

---

## Core sections by paper type

Draft the core sections first, one subsection per message.

### Conference paper (new method)

**C-C1. Method**

```text
Write only the Method subsection "[name]". For the problem setup, define
inputs, outputs, notation, and the objective. For the overview, insert
[FIGURE n: method overview] with a caption. For each component, say what it
does, how it works (numbered equations, every symbol defined), and why it is
needed. Put long proofs in the appendix.
[Standard ending]
```

**C-C2. Experimental setup**

```text
Write a short Experimental Setup subsection: datasets, metrics, baselines,
and key implementation details. Then write an appendix section with the
full details (hyperparameters, compute, seeds, number of runs). Use only the
settings I gave you.
[Standard ending]
```

**C-C3. Results**

```text
Write only the Results subsection "[main results / ablation / analysis]".
Build the LaTeX table from my data exactly; bold the best result per column,
show the metric direction with arrows, and give mean ± std where I provided
it. Say which baseline numbers were re-run and which were copied from
papers. Each paragraph: the question, the result, a short interpretation.
[Standard ending]
```

### Journal article (original research)

**C-J1. Proposed method** and **C-J2. Experimental setup**: as C-C1 and C-C2,
with full details in the main text where the journal has no page limit.

**C-J3. Results**

```text
Write only the Results subsection "[name]". Report results without
interpreting them; interpretation goes in the Discussion. Use my numbers
exactly; build tables from my data. Use past tense for what was done.
[Standard ending]
```

### Dataset paper

**C-D1. Construction** (one subsection per message)

```text
Write only the Dataset Construction subsection "[sources / collection /
preprocessing / annotation / quality control / splits]". Give exact counts
and units from my material, the annotation protocol and agreement measures
I provided, and the split rules. Insert [FIGURE n: construction pipeline]
where useful.
[Standard ending]
```

**C-D2. Statistics**

```text
Write the Dataset Statistics section. Use the statistics I gave you, or
compute them from the attached CSV and show me the code you ran. Build the
statistics table, insert [FIGURE n: label distribution] and [FIGURE n:
examples] with captions, and state any class imbalance or bias plainly.
[Standard ending]
```

**C-D3. Benchmark** (one subsection per message): as C-J3, with the
baselines and protocols I give you.

**C-D4. Availability, license, maintenance**

```text
Write the Data Availability, Licensing, and Maintenance section from my
details only: access link or [TODO], license, intended uses, maintenance
plan, and contact route. Mark anything not provided with [TODO].
[Standard ending]
```

### Survey or review article

**C-S1. Data extraction table** (before the plan; skip if you have one)

```text
For each paper I provided, fill a table with these columns: reference, year,
task, method, data, metrics, main result, limitation. Use only the paper's
real content. Write [CHECK] in any cell you cannot confirm from the text I
gave you. No paragraphs.
```

**C-S2. Review methodology** (systematic reviews)

```text
Write the Review Methodology section from my search details only:
databases, search strings, search date, limits, inclusion and exclusion
criteria, selection process, quality assessment. Use my selection numbers
exactly. Insert [FIGURE n: PRISMA flow diagram] with a caption.
[Standard ending]
```

**C-S3. Background**

```text
Write the Background section: key definitions, the task definition, and
the general pipeline most methods share, with [FIGURE n: general pipeline].
Include only what readers need to follow the review.
[Standard ending]
```

**C-S4. Taxonomy and review** (one category per message)

```text
Write the review of the category "[name]". Give the main idea,
representative works, how they work, strengths, and limitations. Compare
studies with each other; discuss several studies per paragraph and give
more weight to stronger ones. Describe each paper only from its content.
End with a summary table built from the extraction table.
[Standard ending]
```

**C-S5. Datasets, benchmarks, metrics**

```text
Write the Datasets, Benchmarks, and Metrics section. Build the tables only
from my material. Copy each reported result exactly and cite its source
next to it. State that results come from the original papers and that
settings may differ.
[Standard ending]
```

---

## Framing sections

**F1. Update the outline**

```text
Based on the sections written so far, update the outline and the budget.
Show only the changes, including any change to the contribution list.
```

**F2. Introduction**

```text
Write the Introduction in this order: motivation, gap, key insight, main
result with the key number, contributions with section pointers.
[Conference: insert [FIGURE 1: teaser] if it suits the venue.] Leave out a
paper-organization paragraph unless space allows.
[Standard ending]
```

**F3. Related work**

```text
Write the Related Work section using only the references I provided. Group
papers by theme [conference: in 2-4 short paragraphs / journal: in about
1,200-1,800 words]. For each group, give the main ideas and how this work
differs. End with a short positioning statement.
[Standard ending]
```

**F4. Discussion** (journal and dataset papers)

```text
Write the Discussion: interpret the main results, compare them with prior
work using only the references I gave, state the limitations with a response
to each, and give implications. Add no new results.
[Standard ending]
```

**F5. Conclusion**

```text
Write the Conclusion. Restate the problem, approach, and main results with
the same numbers as the results section, add implications or outlook, and
end on the significance of the work. [If the venue requires it, also write a
separate Limitations section.]
[Standard ending]
```

**F6. Abstract**

```text
Write the Abstract as one paragraph within [n] words: context, gap, the
approach and its key idea, main results with numbers and the gain over the
strongest baseline, impact. Use the same numbers as the results section. No
citations, no undefined abbreviations, no identifying links.
```

**F7. Title [and keywords]**

```text
Suggest 5 titles of 8-15 words that state the method or resource, the task,
and the main advantage without overclaiming. [Suggest 5 keywords that are
not already in the title.]
```

---

## Required items and length

**Q1. Venue items**

```text
Write every item [venue] requires: [checklist answers / impact statement /
ethics statement / reproducibility statement / AI use statement / keywords /
highlights / declarations / datasheet]. Answer checklist questions honestly
from my material with a short justification; mark [CHECK] where unsure.
```

**Q2. Appendix**

```text
Write the appendix sections [list]. Label them A, B, ... and add a pointer to
each in the main text. Do not move anything reviewers need to judge the main
claims.
```

**Q3. Fit the limit** (conferences)

```text
The main text is [x lines / pages] over the limit. Suggest cuts in order of
least loss: shorter sentences, merged paragraphs, combined figures or
tables, material moved to the appendix. Do not change margins, fonts,
spacing, or the template. Show me the cuts before applying them.
```

---

## Revision and checks

**V1. Structure and logic**

```text
Revise the full paper for structure and logic only: order, flow, missing
links, repetition, and whether the first page tells the whole story. Do not
edit sentences yet. List the changes.
```

**V2. Language**

```text
Now revise sentences, word choice, and grammar only. Do not change numbers,
results, or citations, and stay within the limit. List the changes as
before/after pairs.
```

**V3. Anonymity and citations**

```text
Check the paper and supplementary material for anything that identifies the
authors: names, affiliations, acknowledgments, funding, first-person
self-citations, links, file paths. Then check every citation and list any
reference that may not exist, has wrong details, or is not cited in the text.
```

**V4. Final check**

```text
Run the final checklist for [venue type] on the full paper. Report pass or
fail for each item with the location of any problem, then list all
remaining placeholders.
```

---

## After review

**A1. Rebuttal** (conference)

```text
Here are the reviews: [paste]. Group and rank the reviewers' main concerns.
Then draft a polite point-by-point response within [one page / n
characters], using only evidence from my paper and the new results I give
you. Keep it anonymous and without links.
```

**A2. Response to reviewers** (journal)

```text
Here are the reviewer and editor comments: [paste]. Make a response
document: quote each comment, answer it, and give the change with its page
and line in the revised manuscript. Use only my paper and the new results I
give you. Promise nothing I have not agreed to.
```

**A3. Camera-ready or revised manuscript**

```text
Prepare the [camera-ready / revised] version: add authors, affiliations,
acknowledgments, funding, and the public code link; apply the changes
promised in the [rebuttal / response]; use any extra page for the
reviewers' main points. List every change.
```

**A4. Cover letter** (journal)

```text
Write a one-page cover letter to the editor of [journal]: the title, the
main contribution in two sentences, why it fits the journal's scope, and the
required statements (originality, no concurrent submission, conflicts of
interest). Use only my details.
```

---

## Tips

- One prompt per message. In a new chat, attach the rules again and paste the
  approved outline and term list.
- Work in the official template from the start; compile after each section to
  track length.
- Give results as tables or CSV, not only as images, so numbers are copied
  exactly.
- Check every number, summary, and citation yourself. Some venues reject
  papers that cite non-existent work.
- Declare AI use as the venue requires.

*Adapted from the AI prompt sheets by Md. Milon Islam (v1.0, October 2026),
used with permission. CC BY 4.0; see [NOTICE.md](../NOTICE.md).*
