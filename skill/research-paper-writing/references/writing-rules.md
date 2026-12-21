# Writing rules

Rules for the text of a research paper. Each rule has an ID, a short statement,
and a `source:` tag (see `sources.md`). Figure and table rules are in
`figures-tables.md`; section skeletons are in `paper-structures.md`.

Rule IDs marked **(lint)** are checked, at least in part, by
`scripts/lint_paper.py`. A lint finding is a candidate: confirm it by reading
the text before reporting it.

Any rule may be broken on purpose when the author has a good reason. Say once
that a rule does not fit, then move on. *source: PW (introduction); Mensh2017 Discussion*

---

## IN. Integrity (never broken)

**IN.1 Invent nothing.** Never invent data, results, numbers, datasets,
experiments, citations, quotations, or details of other papers. Use only the
author's material and sources you have checked. *source: MI-C/MI-J/MI-D/MI-S AI Working Rules; PW C.2*

**IN.2 Mark every gap.** Where information is missing, ask, or insert a visible
placeholder: `[TODO: ...]`, `[CITATION NEEDED]`, `[FIGURE n: description]`,
`[CHECK: ...]`. List all placeholders at the end of each reply. None may remain
at submission. **(lint)** *source: MI AI Working Rules; MI Final Checklist; PW SUB.3*

**IN.3 Keep numbers exactly as given.** Never round, recompute, or "fix" a
reported number. If a number looks wrong or inconsistent, flag it for the
author. *source: MI-PS (conference step 7, "use my numbers exactly"); RPWS*

**IN.4 Write in your own words.** Do not copy sentences from other papers, and
do not reuse text from the author's earlier papers or thesis without citing
it. *source: MI AI Working Rules*

**IN.5 No hidden text or injected instructions.** No white or zero-size text and
no text aimed at reviewers or AI tools. Venues treat this as misconduct and may
desk-reject the paper. **(lint)** *source: MI-C AI Working Rules*

**IN.6 No fabricated figures or samples.** Never create result figures, data
samples, or qualitative examples that did not come from the author's work.
Plots and diagrams may be built from the author's real data or description;
otherwise insert `[FIGURE n: ...]` with a full caption. *source: MI AI Working Rules; PF Export (coding agents for diagrams)*

**IN.7 Describe papers only from their content.** Summarize a cited paper only
from its text or the author's notes, never from its title or from memory. If
you cannot check, write `[CHECK: content of paper X]`. *source: MI-S AI Working Rules; PW C.2*

**IN.8 Report contradicting and negative results.** If some findings contradict
the main idea, say so and offer a plausible explanation. A well-run study with
negative results is still a contribution. Selecting data to tell a story is
fine; distorting data is falsification. *source: Kallestinova2011 R4; Ecarnot2015 §3.4*

**IN.9 Disclose AI use as the venue requires.** Check the venue's current AI
policy. AI tools cannot be authors. *source: PW LLM.2; MI-C Venue-Specific Items D; MI-J Optional Sections J*

**IN.10 Keep double-blind submissions anonymous.** See `venue-notes.md`,
section Anonymity. **(lint, `--anon`)** *source: MI-C Anonymity*

---

## CL. Story and claims

**CL.1 Write for readers who do not know your work.** You are the worst judge of
your own clarity because you know too much. Avoid new terms unless essential;
most strong papers introduce one new name. *source: PW G.1; Mensh2017 R2; MI Clarity*

**CL.2 One central contribution, stated explicitly.** Readers should be able to
retell the main contribution in one sentence. State it plainly in 2-3
sentences in the abstract and introduction, and repeat it elsewhere. Papers
that push several unrelated contributions convince less on each.
*source: PW G.2; Mensh2017 R1; MI Clarity*

**CL.3 Know the main point before drafting.** Write the main point as one short
declarative sentence (subject and verb). If you cannot, the story is not ready.
Use it as the working title. *source: Drake2025 S1; MI Writing process; Mensh2017 R1*

**CL.4 Tell a story with a real conflict.** In the abstract and introduction,
build a tension the reader cannot ignore: an approach that falls short in an
important way, two goals that seem incompatible, or a belief the evidence
contradicts. Present the work as the resolution. Structure the story as
context, content, conclusion at every scale (paper, section, paragraph).
*source: PW G.3; Mensh2017 R3; Drake2025 S2*

**CL.5 Make experiments evidence for the core claims.** Most experiments should
support the main contribution across datasets or settings and against all
essential baselines, not explore side phenomena. *source: PW G.4; Mensh2017 R7*

**CL.6 Do not overclaim.** Prefer a smaller, rigorous claim. Add conditions
where needed. Use "first", "largest", "state of the art", or "solves" only when
fully supported (for a dataset, by the comparison table). Do not stretch a
result: "20 of 25 patients" is not "80% of patients". *source: PW G.5; MI Sentences and style; MI-D Title; Ecarnot2015 §3.4*

**CL.7 Connect methods, results, and findings.** Every method has a result and
every result comes from a described method. Every finding (interpretation)
rests on results, and every result leads to a finding. Check this by listing
both side by side. *source: Drake2025 S5, S7; Ecarnot2015 §3.2-3.3; MI-J Final Checklist*

**CL.8 Use the same words for the objective throughout.** State the objective
and the main contribution in the same terms in the title, abstract,
introduction, discussion, and conclusion. Repeating a term is better than
making readers wonder if a synonym means something else. *source: Ecarnot2015 §3.1; MI-J Clarity; Mensh2017 R4*

---

## ST. Structure

**ST.1 One point per paragraph.** A reader should be able to summarize each
paragraph in one short sentence. If not, split it. *source: PW S.1; MI Paragraph structure*

**ST.2 Shape paragraphs.** Topic sentence (context or question), 3-6
supporting sentences, then a concluding sentence that answers the topic
sentence and leads to the next paragraph. Good topic sentences include a
question, a turning point, a complication, or a development. *source: Drake2025 S13-S15; Mensh2017 R3; MI Paragraph structure*

**ST.3 Paragraph length.** Most paragraphs run 5-8 lines in single-column format
or up to about 14 lines in double-column format (excluding citations). Merge
paragraphs shorter than 3 lines. *source: PW S.2*

**ST.4 Avoid zig-zag; use parallel form.** Cover each topic in one place
(only the central idea recurs). Put related points next to each other. Give
parallel points the same sentence structure. *source: Mensh2017 R4; MI Paragraph structure*

**ST.5 Cut sentences that do not serve the paragraph.** *source: Drake2025 S15; MI Paragraph structure; Ecarnot2015 §3.1*

**ST.6 No method-level detail in the introduction.** Data versions, tools, and
hyperparameters belong in the method section. If a phrase in the introduction
needs context not yet given, move it. *source: PW S.4*

**ST.7 Give the core contribution enough room.** The section that carries the
main contribution (method, benchmark construction, or analysis) must be long
and detailed enough. *source: PW S.5*

**ST.8 Show failure cases.** Especially for vision-language, VQA, and
generation work; the appendix is fine. *source: PW S.6; MI-C Experiments (analysis)*

**ST.9 Discuss limitations explicitly.** List caveats, assumptions, and
anticipated objections, and pair each with a response (a qualification, answer,
or mitigation). A response that only names a problem without judging its effect
is weak. *source: PW S.7; Drake2025 S8-S9; Mensh2017 R8; MI-J Discussion*

**ST.10 The conclusion goes beyond the abstract.** Restating key results
briefly is fine, but add implications, interpretation, or outlook. Add no new
results. End on the significance of the work, not on a caveat or a generic
"more research is needed". *source: PW S.10; Drake2025 S10; MI Conclusion; Kallestinova2011 §3.4*

**ST.11 Specific section titles.** Standard titles are fine for standard
sections. For method and analysis sections, consider a question or a short
description of what is done. Result subsection headers can be declarative
statements of each finding. *source: PW S.11; Mensh2017 R7*

**ST.12 No subsubsections and no lone subsections.** **(lint)** *source: PW S.12*

**ST.13 A self-contained abstract.** One paragraph that tells the complete
story and stands alone: no citations, no undefined abbreviations, no
judgmental words, within the venue's limit (see CH.14 for lengths).
**(lint)** *source: Mensh2017 R5; Ecarnot2015 §3.5; MI Abstract; PW S.3*

---

## LG. Language

**LG.1 Cut words that add no meaning.** "X is a method that does" becomes "X
does"; "in order to" becomes "to". *source: PW L.1*

**LG.2 No self-praise.** Avoid words that judge your own work, such as novel,
critical, great, remarkable. "New" or "comprehensive" are fine when true.
**(lint)** *source: PW L.2; MI Title ("A novel approach to...")*

**LG.3 No intensifiers.** Avoid clearly, obviously, very, really, quite,
basically, fairly, virtually. They add words and lower credibility.
**(lint)** *source: MI Sentences and style; Kallestinova2011 R4*

**LG.4 Prefer verbs to nouns.** Replace a weak verb plus a nominalization ("we
provide an argument that", "there is a disruption of") with the verb ("we
argue", "is disrupted"). *source: Kallestinova2011 R4; MI Sentences and style*

**LG.5 No grammar or spelling errors, including captions.** Captions change at
the last minute; check them again after every edit. *source: PW L.3*

**LG.6 Sentence length.** Mix long and short sentences; aim for about 15-20
words on average and split sentences longer than about 30 words. Do not chain
clauses with which, that, and, or -ing forms; start a new sentence instead.
**(lint, info)** *source: PW L.4; MI Natural human style*

**LG.7 Cite claims about common belief.** Do not write "widely believed" or
"commonly assumed" without a citation. **(lint)** *source: PW L.5*

**LG.8 Avoid AI-sounding words.** For example: delve, underscore, showcase,
pivotal, seamless, groundbreaking, tapestry, realm, "it is worth noting that",
"in the realm of". Use plain, specific words. **(lint)** *source: PW L.6; MI Natural human style*

**LG.9 Keep tense consistent within a section.** Which tense to use depends on
the paper type; see CH.5. *source: PW L.7; MI Sentences and style; Ecarnot2015 Table 2*

**LG.10 No contractions.** "isn't" becomes "is not". **(lint)** *source: PW L.8*

**LG.11 Define abbreviations at first use, and use few.** Abbreviations mean
different things in different fields. An abbreviation tied to a cited work may
be used without expansion. *source: PW L.9; Mensh2017 R2; MI Clarity; NRBioeng2024*

**LG.12 Use "e.g.," and "i.e.," correctly.** "e.g." means for example, "i.e."
means that is; write both with periods and follow them with a comma.
**(lint)** *source: PW L.10*

**LG.13 One voice per paragraph; vary sentence starts.** Do not switch between
active "we" and passive within a paragraph. Do not start many sentences in a
row with "We" (or with "[Author] et al." in surveys). **(lint, info)** *source: Kallestinova2011 R3; MI Sentences and style; MI-S Natural human style*

**LG.14 One English variant.** US or UK spelling, as the venue requires, but not
both. **(lint)** *source: MI Final Checklist*

**LG.15 No judgmental words in the abstract and results.** Avoid
"surprisingly", "interestingly", and similar words; report, then interpret in
the right place. **(lint, abstract)** *source: MI-J Abstract; Ecarnot2015 §3.3*

**LG.16 Criticize prior work with care.** Prefer stating your own strength ("this
study had enough power to detect ...") over asserting another paper's weakness.
When paraphrasing others, keep their emphasis. *source: Ecarnot2015 §3.4*

**LG.17 Exact numbers with units.** Write "12,480 images from 37 sources", not
"many images". *source: MI-D Clarity*

**LG.18 Simple, direct academic English.** Common words, short sentences,
correct grammar; write as a careful researcher, not as a marketing text.
Use semicolons and colons only when needed. *source: MI Sentences and style; MI Natural human style*

---

## FM. Formatting

**FM.1 Be consistent.** Pick one form and keep it: italic or plain "e.g.";
dashes; names ("GPT-4" not also "GPT 4"); hyphenation ("pre-training" not also
"pretraining"). **(lint)** *source: PW F.1; MI Clarity*

**FM.2 Few dashes.** Use at most a couple of dashes in the whole paper. Use the
en dash only for ranges (`2019--2024` in LaTeX). Replace long dashes with a comma,
brackets, or a new sentence. **(lint)** *source: PW F.2; MI Natural human style*

**FM.3 Bold and italic sparingly.** Not in running text, except short run-in
paragraph headings and the best results in tables. *source: PW F.3; MI Natural human style*

**FM.4 Sentence case.** Capitalize sentence starts, titles, and proper nouns
only; not after a colon or dash, not in table headers or figure labels.
**(lint, captions)** *source: PW F.4*

**FM.5 Paragraph headings.** Use one consistent run-in style and capitalize
only the first word ("Mask sampling strategy."). `assets/preamble.tex` has a
macro. *source: PW F.5*

**FM.6 Sensible precision.** One decimal is usually enough (81.2%, not 81.23%).
Suggest the change; never alter the author's numbers yourself (IN.3).
**(lint, info)** *source: PW F.6*

**FM.7 Consistent number style.** Either `$82.8$` or `82.8`, consistently within
the text and within tables. **(lint, info)** *source: PW F.7*

**FM.8 Number and define equations.** Number displayed equations and define
every symbol right after the equation where it first appears. **(lint, info)**
*source: MI-C Method; MI-J Proposed Method*

**FM.9 Macros for method names.** Define `\method` (with `xspace`) so the name
can change in one place. *source: PW P.3*

---

## LY. Layout (do last)

**LY.1 No widow lines or widow paragraphs.** *source: PW LA.1*

**LY.2 Do not squeeze early.** Keep the draft uncrowded; fit the page limit only
at the end. *source: PW LA.2; MI-C Writing process*

**LY.3 Place floats near their text,** usually right after the text that
describes the setting. *source: PW LA.3*

**LY.4 Fix spacing locally, never globally.** Adjust spacing around a float only
where the venue allows it. Never change margins, fonts, line spacing, or the
template style to save space. **(lint)** *source: PW LA.4; MI-C AI Working Rules*

---

## CI. Citations and bibliography

**CI.1 Precise citations.** Each citation must be relevant to the claim and more
relevant than the papers you did not cite. A careful selection beats citing
everything. *source: PW C.1; Ecarnot2015 §3.1*

**CI.2 Verify every reference.** It must exist, with correct title, authors,
year, and venue, and be the paper you mean (two papers can share a method
name). Never trust generated bib entries. Some venues reject papers that cite
non-existent work. **(lint, partial)** *source: PW C.2; MI-C References*

**CI.3 Judge the reference count by coverage.** The sources give different
reference points: PW C.3 reports 60+ (90+ for mainstream topics) for its lab's
ML papers; MI gives about 30-60 (conference), 40-50 (journal), 40-60
(dataset), and 100-150 (survey). Treat these as context, not targets. The
linter flags only counts below 30. **(lint, info)** *source: PW C.3; MI-C/MI-J/MI-D/MI-S References*

**CI.4 Healthy density.** Not too many or too few citations, and not
concentrated in one place. *source: PW C.4*

**CI.5 `\citet` vs `\citep`.** If the sentence still reads correctly without
the citation, use `\citep`; if the citation is a sentence part, use `\citet`.
With numeric styles, do not use a bracket as the subject ("[12] show"); name
the authors. **(lint)** *source: PW C.5*

**CI.6 Format the bibliography for the venue type.** See CH.9. **(lint)**
*source: PW C.6; MI References*

**CI.7 No duplicate entries.** **(lint)** *source: PW C.7*

**CI.8 Space before every citation.** **(lint)** *source: PW C.8*

**CI.9 Multiple citations in time order.** **(lint, info)** *source: PW C.9*

**CI.10 Soft citation colors** (no red, pink, or light green). *source: PW C.10*

**CI.11 Prefer published, original, recent sources.** Use the published
version over the arXiv version when one exists. Cite original papers rather
than secondary sources; prefer recent peer-reviewed work. **(lint, arXiv)**
*source: PW C.6; MI-J References*

**CI.12 Cite broadly.** Cite a diverse range of research groups, not mainly your
own. In surveys, prefer non-integral citations ("as shown in [12]") unless the
author's role matters. *source: MI-S References and Sentences; NRBioeng2024*

---

## AX. Appendix and supplementary material

**AX.1 Same standards as the main body.** *source: PW AP.1*

**AX.2 No near-empty pages** holding one small float. *source: PW AP.2*

**AX.3 Isolate layout** with `\newpage` at appendix section breaks, unless it
leaves a page more than half empty. *source: PW AP.3*

**AX.4 Every appendix reference resolves,** and numbers updated in the main text
are updated in the appendix too. **(lint, undefined refs)** *source: PW AP.4*

**AX.5 Text for every section;** never only a table or plot. *source: PW AP.5*

**AX.6 Real paragraphs,** not strings of 1-3 line fragments. *source: PW AP.6*

**AX.7 Table of contents** if the appendix is longer than about 5 pages. *source: PW AP.7*

**AX.8 Naming.** Where the appendix follows the main paper, start it with
`\section*{\Large Appendix}` and call it "Appendix". Where the venue requires a
separate supplementary file, follow the venue; see CH.10. *source: PW AP.8; MI-C Appendix*

**AX.9 The main paper stands alone.** Reviewers need not read the appendix.
Never move content that reviewers need to judge the main claims, and never put
an improved method or new results on extra datasets only in the supplement.
*source: MI-C Main Structure (appendix note)*

---

## AI. Working with AI tools

**AI.1 Suggestions first.** For review and polishing, propose minimal edits as
suggestions; the author decides. Edit files only when asked, and change only
what was approved. *source: PW LLM.1*

**AI.2 Inputs and plan before prose.** Collect the author's material and list
what is missing first. Write no full paragraphs until the author approves the
main point, contributions, outline (with page or word budget), and term list.
*source: MI AI Working Rules; MI-PS steps 1-3*

**AI.3 Small steps.** One section or subsection per request; keep the approved
outline and term list in context, and re-attach them in a new session.
*source: MI-PS Tips*

**AI.4 Thinking before phrasing.** AI tools help most at revision and editing,
after the author has shaped the reasoning. Fluent text is not a substitute for
a clear argument. *source: Drake2025 (introduction)*

**AI.5 Check the whole project, more than once.** A coding agent can read the
`.tex` source and the PDF together. Run checks with more than one strong model
and in fresh sessions; each run finds new problems. *source: PW LLM.3, LLM.4*

**AI.6 Drafts are proposals.** AI-drafted text must be revised by the author in
their own voice and checked for every number and citation. *source: MI-PS Tips; PW LLM.1*

---

## PR. Process

**PR.1 Outline first.** One informal line per planned paragraph, built around
the results; choose the target venue at this stage. *source: Mensh2017 R9; MI Writing process; Kallestinova2011 R2*

**PR.2 Drafting order.** Start from the material you know best (method and
results), update the outline, then write the introduction, related work,
discussion, conclusion, abstract, and title. Per-type orders are in
`paper-structures.md`. *source: MI Writing process; Kallestinova2011 §3; Drake2025 S3-S7*

**PR.3 Draft, then revise in two passes.** Write the first draft without
editing. Revise structure and logic first (order, flow, missing links), then
sentences, words, grammar, and spelling. *source: Kallestinova2011 §3, §4; MI Writing process*

**PR.4 Spend time where readers look.** Title, abstract, figures, first page, and
the main results table get the most readers. *source: Mensh2017 R9; MI-C Writing process*

**PR.5 Get test readers.** Ask colleagues, including non-specialists, to read
the outline and drafts. Vague feedback usually means the story did not land;
specific feedback points to a paragraph's logic. *source: Mensh2017 R10; Kallestinova2011 R2, §4*

**PR.6 Write regularly.** Block 1-2 hour writing sessions in the calendar and
keep them. *source: Kallestinova2011 R1*

**PR.7 Revision tactics.** Revise about five pages at a time; read aloud; keep a
list of your own common errors and search for them; read a printed copy line
by line. *source: Kallestinova2011 §4*

**PR.8 Project setup.** Work in the official template from day one. Keep one
`main.tex`. Remove outdated files from the project. *source: PW P.2, P.4; MI-C Writing process*

---

## SB. Submission, code release, and dissemination

**SB.1 Fill the page limit exactly** for conference submissions; arXiv versions
need not. *source: PW SUB.1*

**SB.2 Keep the abstract in sync** on OpenReview and arXiv with the final PDF;
strip LaTeX commands and check math and links. *source: PW SUB.2*

**SB.3 Clean the source.** Turn author comments off, remove LaTeX comments and
unused files; the source becomes public on arXiv. **(lint)** *source: PW SUB.3*

**SB.4 After acceptance,** note the venue in the arXiv comments field. *source: PW SUB.4*

**SB.5 Release code properly.** The README gives the key commands, the paper
title, authors, institutions, links, license, acknowledgements, and a BibTeX
entry; links are clickable. *source: PW CR.1-CR.4*

**SB.6 Share without hype.** Code, a thread or post, a project page or blog, a
short talk video, and invited talks help work reach readers. *source: PW D.1-D.6*

---

## CH. Choices where sources differ

Each item gives a default by paper type and says when the other option fits.
The author can override any default.

**CH.1 Related work position.** *Conference:* before the conclusion, so the
motivation flows from the introduction into the method; place it after the
introduction only if readers need the background first (PW S.8; MI-C notes both
placements are used). *Journal, dataset, survey:* after the introduction, as
journals usually expect (MI-J, MI-D, MI-S).

**CH.2 Related work length.** *Conference:* 2-3 solid paragraphs, at most 4, each
started with `\paragraph{}` (PW S.9; MI-C 2-4 short paragraphs). *Journal:*
1,200-1,800 words grouped by theme with a closing positioning statement (MI-J).

**CH.3 Contribution list.** State contributions explicitly in prose in all
cases (PW G.2). A list of 3-4 specific, verifiable bullets, each tied to the
section or experiment that supports it, is the default (MI); drop it when space
or style argues against it.

**CH.4 What the conclusion may add.** No new results or data (MI, PW S.10).
Implications, interpretation, and future directions are welcome (PW S.10;
MI-J Conclusion and Future Work). "Conclusion and Discussion" is a useful title
for conference papers without a Discussion section (PW S.10).

**CH.5 Tense.** *Conference:* simple present throughout each section; related
work may use past (PW L.7). An alternative used by MI-C: present for the
method and what the paper shows, past for what was done in experiments and for
prior findings. *Journal:* present for established facts and what the paper
shows; past for prior studies and for what was done (method, setup, results);
present perfect for ongoing research (MI-J; Ecarnot2015 Table 2). *Dataset:* past
for collection, annotation, and testing; present for what the dataset contains
and what tables show (MI-D). *Survey:* present for current knowledge; past for
what a specific study did; present perfect for areas studied by many groups
(MI-S). In all cases keep tense consistent within a section (PW L.7).

**CH.6 Voice and first person.** Active "we" and passive are both acceptable
(MI; Kallestinova2011 R3 notes methods sections lean passive). Keep one voice
per paragraph. The optional `FORMAL` profile removes first person entirely.

**CH.7 Emphasis in results tables.** Bold the best result per column (PF
Tables; MI-C). Show the metric direction with ↑/↓ (MI-C). Underlining the
second best is MI-C's default for main comparison tables; it adds a second
emphasis style, so use it only there, or drop it for the cleaner PF look.

**CH.8 Reference count.** No fixed target; see CI.3.

**CH.9 Bibliography format.** *Conference (natbib or numeric styles):* short
venue names (CVPR, ICML), no page or volume fields, `@inproceedings` for
conference papers and `@article` for arXiv, published versions over arXiv (PW
C.6). *Journal:* the journal's own citation style, which often requires volume
and pages (MI-J). The linter's `--venue journal` switches the conference-only
checks off.

**CH.10 "Appendix" vs "supplementary material".** When the appendix follows the
main paper, call it "Appendix" (PW AP.8). When the venue requires a separate
supplementary file (for example the CVPR family; MI-C), refer to its sections by
label. When a journal prescribes wording such as "Supplementary Table S1",
follow the journal (MI-J).

**CH.11 AI drafting vs suggestions only.** *Review and polishing:* suggestions
with before/after blocks (PW LLM.1). *Drafting, only when the author asks:* follow
the step-by-step workflow in `drafting-workflow.md` (MI-PS), and treat every
draft as a proposal (AI.6).

**CH.12 Figures made with AI help.** Never fabricate results or samples (IN.6;
MI). Diagrams and plots built from the author's real data or description are
fine and often easier to iterate in code (PF Export).

**CH.13 Manual spacing.** Local spacing fixes around floats where the venue
permits (PW LA.4); never global template changes (MI-C). See LY.4.

**CH.14 Abstract length.** Venue limit first. PW S.3 suggests under 18
single-column lines; MI gives 150-250 words for conferences and 200-250 for
journals. These are compatible.

**CH.15 Results with or without interpretation.** *Conference:* each results
paragraph goes question, result, short interpretation (MI-C; Mensh2017 R7).
*Journal and dataset:* report in Results and interpret in Discussion (MI-J;
MI-D; Ecarnot2015 §3.3), unless the journal uses a combined Results and
Discussion section (MI-J Format note; Kallestinova2011 §3.2).

---

## FORMAL. Optional style profile

Off by default. Turn it on when the author asks for it, or with the linter flag
`--profile formal`. Contributed by Md Rezwanul Haque. *source: FORMAL*

**FORMAL.1 No first person** (we, our, us). Use the paper or the method as the
subject for contributions ("This paper introduces ...", "\method reduces ...")
and passive voice for procedures. Rewrite "In this paper, we propose" as "This
paper proposes". **(lint)**

**FORMAL.2 No long dashes at all** (`---`, `—`); `--` only for ranges. **(lint)**

**FORMAL.3 No stock connectors:** thereby, furthermore, moreover, additionally,
notably, leverage(s), "emerges as", "is observed to", "a growing line of work".
**(lint)**

**FORMAL.4 No "supplementary" in main-text wording;** refer to appendix sections
by label. **(lint)**

**FORMAL.5 No competitor paper names used as recipes in prose** ("we follow
X's recipe"); describe the procedure itself and cite it.

**FORMAL.6 Deliver edits as before/after blocks or find-and-replace pairs,**
never as full-file rewrites.
