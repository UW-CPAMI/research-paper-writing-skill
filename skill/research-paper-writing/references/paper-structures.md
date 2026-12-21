# Paper structures

Section skeletons for four paper types, followed by recipes for the sections
every paper has. Word and page budgets come from the MI guidelines and are
starting points: the venue's or journal's own limits always win, and any
section may sit at the low or high end of its range as long as the total fits.

Choose the type first:

| The main contribution is ... | Use |
|---|---|
| A new method with experiments, for a conference | Conference skeleton |
| A new method with experiments, for a journal | Journal skeleton |
| A new dataset or benchmark | Dataset skeleton (conference dataset tracks: dataset content + conference limits and anonymity) |
| An organized, critical review of published work | Survey skeleton |

Most journals use the IMRAD order (Introduction, Methods, Results, Discussion);
always check the journal's instructions for authors. *source: Ecarnot2015 §3*

---

## Conference paper (new method)

*source: MI-C Main Structure. Typical venues listed in MI-C: NeurIPS, ICML,
ICLR, AAAI, IJCAI, CVPR, ICCV, ECCV, WACV, BMVC, ACL, EMNLP, NAACL, COLING,
EACL, KDD, SIGIR, CoRL, ICRA, IROS, MICCAI.*

Conference papers have strict page limits, are mostly double-blind, and are
judged quickly; reviewers often decide from the title, abstract, first-page
figure, contributions, and main results table. The first page should tell the
whole story. *source: MI-C Scope; MI-C Writing Rules (Clarity)*

| # | Section | Budget (8-page two-column paper) | Contents |
|---|---|---|---|
| 1 | Title | 8-15 words | Method name and short description, task, key advantage if it fits; no "A study of", no "A novel approach to" |
| 2 | Abstract | 150-250 words, within the venue limit | See the abstract recipe below; one paragraph, no citations, no undefined abbreviations, no identifying links |
| 3 | Introduction | ~1-1.25 pages (700-900 words) | Motivation; gap with key citations; key insight in 2-3 sentences; teaser figure on page 1 (common in vision and robotics); main result in one sentence with the key number; 3-4 contributions with section pointers; skip the organization paragraph unless space allows |
| 4 | Related work | ~0.5-0.75 page (350-550 words) | 2-4 short themed paragraphs; per theme: main ideas, key works, how this paper differs; critical, not a list. Position: see CH.1 |
| 5 | Method | ~2-2.5 pages (1,400-1,800 words) | Problem setup (notation, inputs, outputs, objective); overview figure; each component with its rationale; numbered equations with symbols defined; optional algorithm box; training and inference details; long proofs to the appendix |
| 6 | Experiments | ~2.5-3 pages (1,700-2,100 words) | Brief setup (full details in the appendix); one main comparison table on the same data, splits, and metrics; mean ± std or confidence intervals where expected; ablation of each component; analysis (efficiency, sensitivity, qualitative, failure cases); paragraphs go question, result, short interpretation |
| 7 | Conclusion | ~0.25 page (150-250 words) | Problem, method, main results, no new results; main limitation and future work in 1-2 sentences if there is no Limitations section; end on significance |
| 8 | Limitations | 100-300 words, where required | MI-C lists ACL, EMNLP, NAACL, EACL, COLING (after the conclusion, outside the page limit) and CoRL (inside the limit); honest assumptions, failure settings, cost; nothing new |
| 9 | References | usually 30-60 | Published versions; every detail verified; template style |

Main text (sections 3-7) fills the page limit; for an 8-page two-column paper
that is about 5,000-6,500 words depending on floats. Method plus Experiments
take about 60-65% of the main text. *source: MI-C Main Structure*

Appendix: most venues allow one after the references or a separate
supplementary file, but the main paper must stand alone (AX.9).
*source: MI-C Main Structure*

**Drafting order:** Method → Experiments → update the outline → Introduction →
Related work → Conclusion → Abstract → Title. *source: MI-C Writing process*

---

## Journal article (original research, new method)

*source: MI-J Main Structure. Target about 10,000 words of main text.*

| # | Section | Budget | Contents |
|---|---|---|---|
| 1 | Title | 8-15 words | Method name, task, domain or data type if important, key advantage (optional); no overclaiming |
| 2 | Abstract | 200-250 words, within the journal limit | Context, gap, objective, method, results with numbers, take-home message; structured headings if the journal asks |
| 3 | Keywords / Index Terms | 4-6, or as required | Task, method, domain, data type; "Keywords" (Elsevier, Springer), "Index Terms" (IEEE), "CCS Concepts" plus keywords (ACM); avoid repeating the title |
| 4 | Introduction | 1,000-1,400 words | Motivation; background with key citations; gap; objective; 2-3 research questions where appropriate; core idea; 3-4 contributions; organization paragraph |
| 5 | Related work | 1,200-1,800 words | Grouped by theme; per group: ideas, representative works, limitations; critical comparison; closing positioning statement; optional comparison table |
| 6 | Proposed method | 2,000-3,000 words | Overview figure; problem formulation; module by module with rationale; derivations where applicable; numbered equations and pseudocode; loss and training; optional complexity analysis |
| 7 | Experimental setup | 700-1,100 words | Datasets (source, size, splits, preprocessing); assumptions for theory or simulation; metrics and baselines, each with the reason it was chosen; implementation details and seeds; evaluation protocol and number of runs |
| 8 | Results | 1,900-2,700 words | Main results; comparison with the state of the art; ablation; sensitivity and efficiency; statistics (significance tests, mean ± std); qualitative results and failure cases. Report only; same order as Method and Setup; question, data, answer |
| 9 | Discussion | 900-1,300 words | Key findings; why the method works; comparison with the literature; limitations with responses; threats to validity; practical implications |
| 10 | Conclusion and future work | 400-600 words | Problem and solution; main results without new information; 2-3 concrete future directions; end on significance |
| 11 | References | 40-50 | Every non-original idea cited; recent peer-reviewed sources; original papers; journal style |

Main text (sections 4-10): 9,000-11,000 words. If the journal requires it,
merge Results and Discussion, or move limitations into a Limitations section
before the conclusion. *source: MI-J Main Structure, Format note*

Optional sections (highlights, graphical abstract, nomenclature, declarations,
appendix, supplementary material, biographies) are in `venue-notes.md`.

**Drafting order:** Proposed method → Experimental setup → Results → update the
outline → Introduction → Related work → Discussion → Conclusion → Abstract →
Title. *source: MI-J Writing process*

---

## Dataset paper

*source: MI-D Main Structure. Target about 9,000 words of main text.*

Before writing, the dataset should be ready to release: hosted, licensed,
documented, with a fixed version number. Compute every statistic from that
version and write the version number in the paper. Data journals with fixed
headings (MI-D names Scientific Data Data Descriptors and Data in Brief) use
their own section names and do not allow interpretation or a Discussion
section; move this content into their headings. *source: MI-D Scope; MI-D Writing process*

| # | Section | Budget | Contents |
|---|---|---|---|
| 1 | Title | 8-15 words | "[Name]: A Dataset for [Task] in [Domain]"; include "dataset" or "benchmark"; short unique name; no "largest" or "first" unless the comparison table proves it |
| 2 | Abstract | 200-250 words | Task and why it matters; what existing datasets lack; "We introduce [Name], a dataset of [N] [items] for [task]"; how it was built; key statistics; best baseline result and what it shows; license and availability |
| 3 | Keywords | 4-6 | Include "dataset" or "benchmark", plus task, data type, domain, language |
| 4 | Introduction | 900-1,300 words | Motivation; why data is the bottleneck; gaps in existing datasets; what the new dataset offers; 3-4 contributions; organization |
| 5 | Related datasets and work | 1,000-1,500 words | Datasets grouped by type; what each group covers and misses; comparison table (name, year, size, data type, language, annotation, license, availability); task methods in brief; how the new dataset differs |
| 6 | Dataset construction | 1,800-2,500 words | Pipeline figure; sources and their terms; collection and consent; cleaning with counts removed per step; annotation (labels, guidelines, annotators, training, payment, tool); quality control (agreement metric, disagreement resolution); splits and leakage prevention |
| 7 | Statistics and analysis | 900-1,300 words | Statistics table per split and class; distribution plots and class imbalance; diversity; real examples; comparison with existing datasets; known biases |
| 8 | Benchmark experiments | 1,500-2,200 words | Tasks and protocol; metrics and baselines with reasons; implementation details; results with mean ± std and human performance if measured; per-category and error analysis; cross-dataset tests if possible; challenging but learnable; report only |
| 9 | Discussion and limitations | 800-1,200 words | What the benchmark shows; intended and unsuitable uses; limitations with effects and fixes; threats to validity (including overlap with model pretraining data) |
| 10 | Ethical considerations | 200-400 words | Ethics approval or why not needed; consent and privacy; source copyright and redistribution; annotator treatment; misuse and mitigation |
| 11 | Data availability, licensing, maintenance | 300-600 words | Repository with DOI; access; license; data records and file structure; usage notes and code; datasheet or data card; maintenance and versioning |
| 12 | Conclusion and future work | 300-500 words | Gap and dataset; key statistics and findings with the same numbers; planned extensions; value for the community |
| 13 | References | 40-60 | Every dataset, tool, model, and baseline cited, as their authors ask |

Main text (sections 4-12): 8,000-10,500 words; sections 6-8 take about 55-65%.
*source: MI-D Main Structure*

Dataset-specific integrity: never invent counts, statistics, agreement scores,
licenses, ethics approval numbers, consent procedures, or annotator payment;
every number comes from the author's material or from code run on the author's
data; describe other datasets only from their papers or official pages; show no
personal or sensitive examples unless the author confirms permission and
anonymization. *source: MI-D AI Working Rules*

**Drafting order:** Construction → Statistics → Benchmark → Data availability →
Related datasets → Discussion → Ethics → Introduction → Conclusion → Abstract →
Title. Write the datasheet before the paper. *source: MI-D Writing process*

---

## Survey or review article

*source: MI-S Main Structure. Target about 12,000 words of main text.*

Check first that the topic is timely: as a rule of thumb, at least 30 relevant
primary papers from the last 2-3 years, and a clear reason why a new review is
needed. Find a compelling angle. *source: NRBioeng2024; MI-S Scope*

A *systematic* review uses a defined search, explicit selection criteria, and a
full methodology section so others can repeat it; a *narrative* review selects
papers from the authors' knowledge and describes how papers were found in a
short paragraph. Systematic reviews reduce selection bias. *source: Gulpinar2013; MI-S Scope*

| # | Section | Budget | Contents |
|---|---|---|---|
| 1 | Title | 8-12 words | Key terms (task, method family, domain); shows it is a review; may state the angle; avoid "advances", "emerging", "recent" |
| 2 | Abstract | 200-250 words | Topic and why now; why a new review is needed; scope and time range; how papers were found and how many (systematic); taxonomy, datasets, comparison; key findings and open challenges; no citations; a miniature of the review |
| 3 | Keywords | 4-6 | Include "survey", "review", or "systematic review" |
| 4 | Introduction | 1,200-1,800 words | Background; problem in the field; why a review now; existing surveys and what they miss (comparison table); scope; 3-5 research questions; 3-5 contributions; organization |
| 5 | Background | 800-1,200 words | Definitions; task definition and notation; shared pipeline with a figure; short history if useful |
| 6 | Review methodology (systematic only) | 600-1,000 words | Guideline followed (for example PRISMA 2020, Kitchenham); databases and last search date; full search string; inclusion and exclusion criteria with reasons; selection process; counts per stage with a PRISMA flow diagram; quality assessment; data extraction |
| 7 | Taxonomy and review | 4,000-5,500 words | Taxonomy figure with the grouping criterion; one subsection per category; per category: idea, representative works, strengths, limitations; compare and contrast; weight stronger studies more; summary table per category; link back to research questions |
| 8 | Datasets, benchmarks, metrics | 1,000-1,500 words | Dataset table; metric definitions; benchmark table with the source of every number and a note that settings may differ; gaps in datasets |
| 9 | Discussion and lessons learned | 1,200-1,800 words | Answer each research question; trends; lessons; conflicting findings and reasons; established findings kept apart from the authors' views; limitations of the review |
| 10 | Open challenges and future directions | 1,000-1,500 words | 4-6 specific challenges, each with why it matters, partial solutions, and concrete directions or milestones, supported by the review |
| 11 | Conclusion | 500-800 words | Answer the overall question; summarize the taxonomy and findings; one take-home message; few or no citations; end with the outlook |
| 12 | References | 100-150 | Every reviewed paper; recent and foundational work; original papers; diverse groups |

Main text (sections 4-11): 10,500-14,000 words; sections 5 and 7-10 take about
70-80%. *source: MI-S Main Structure*

Survey writing rules that matter most:
- Write an idea-driven review: each paragraph makes a point and uses several
  studies as evidence. Never one paper per paragraph, never a chronological
  list. *source: MI-S Paragraph structure; NRBioeng2024*
- Compare and contrast: what works, what does not, why; common themes,
  conflicting results, bottlenecks. *source: NRBioeng2024; MI-S Taxonomy*
- Make clear whether a statement is an established finding or the authors'
  hypothesis. *source: NRBioeng2024; MI-S Clarity*
- Weigh studies by quality; when studies disagree, do not decide by majority
  vote; start from the largest, best-designed study. *source: Gulpinar2013; MI-S Taxonomy*
- Copy every reported result exactly from its source and cite the source next
  to the number. *source: MI-S AI Working Rules*
- A good review should teach something new even to experts and leave readers
  with ideas for new work. *source: NRBioeng2024*

**Drafting order:** Review methodology → Background → Taxonomy and review →
Datasets → Discussion → Open challenges → Conclusion → Introduction → Abstract →
Title. *source: MI-S Writing process*

---

## Section recipes (all paper types)

### Title
The title is read far more often than the paper; it should carry the central
contribution and remind the authors to stay focused. Return to it often.
*source: Mensh2017 R1*

### Abstract
Broad, then narrow, then broad: context that narrows to the gap and why it
matters; "here we" plus the approach; the key results with numbers; the
conclusion that answers the gap, and the broader significance. Do not present
results before the reader can understand them. The abstract must stand alone.
*source: Mensh2017 R5; Ecarnot2015 §3.5; MI Abstract*

Conference recipe: context (1-2 sentences), gap (1), key idea and why it works
(1-2), results with numbers and the gain over the strongest baseline (1-2),
impact or code availability (1). *source: MI-C Abstract*

### Introduction
Build the gap in progressively narrower paragraphs (field gap, subfield gap,
the specific gap this paper fills), each paragraph moving from context through
what is known to the critical unknown. The last paragraph summarizes what the
paper does and finds. No broad literature review beyond what motivates the
paper. *source: Mensh2017 R6*

The same logic as three "moves" (Swales's CARS model, as presented by both
papers): establish the territory (importance, prior work), create a niche (the
gap), occupy the niche (purpose, questions, main findings, value, structure).
Do not hold the main findings back for suspense. *source: Drake2025 S6; Kallestinova2011 R5, Table 3*

### Method
Explicit enough that others can repeat the work: concrete parameters and
settings, not "were trained". Cite a published method instead of re-describing
it. Pair each step with its rationale ("To estimate X, Y was done").
*source: Kallestinova2011 R3; Drake2025 S3-S4; Ecarnot2015 §3.2*

### Results
A sequence of statements that build the argument; each paragraph opens with the
question it answers, presents the evidence, and closes with the answer. The
first paragraph can summarize the overall approach for readers who skip the
method. Present results in the same order as the methods. Be selective: present
the results the argument needs, not every record.
*source: Mensh2017 R7; Ecarnot2015 §3.3; Kallestinova2011 R4*

### Discussion
Open with the main findings (the answer to the introduction's question) and
their meaning; consider alternative explanations; compare with published work
and explain discrepancies; state limitations with responses; close with
implications, applications, or the new question the work opens.
*source: Kallestinova2011 R6, Table 4; Mensh2017 R8; Drake2025 S7-S9; Ecarnot2015 §3.4*

### Closing paragraph
Give it its own thesis, linked explicitly to the paper's thesis. End on a
positive, forward-looking note: the main finding, a new question, or a concrete
application; not on a caveat. *source: Drake2025 S10; MI Conclusion*
