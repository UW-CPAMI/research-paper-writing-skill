# Drafting workflow (AI-assisted)

Use this only when the author asks for help drafting. For review and polishing,
use suggestion mode (AI.1). The workflow adapts the MI prompt sheets, which
send one step per message so the tool does not skip rules.
*source: MI-PS; MI AI Working Rules*

Authors can copy the prompts in `prompts/drafting-prompts.md` (repository root)
into any chat assistant. An agent with this skill follows the same steps.

## Ground rules for every step

- Use only the author's material and the approved term list (IN.1, AI.2).
- Mark every gap with `[TODO: ...]`, `[CITATION NEEDED]`, `[CHECK: ...]`, or
  `[FIGURE n: ...]` and list them at the end (IN.2).
- Keep numbers exactly as given (IN.3). Give results as tables or CSV, not
  only images, so they are copied exactly. *source: MI-PS Tips*
- Keep the text anonymous for double-blind venues (IN.10).
- End every draft with the word count (and an estimated page count for
  conferences) and the placeholder list. *source: MI-PS common ending*
- One section or subsection per step. In a new session, re-attach the
  guideline and paste the approved outline and term list. *source: MI-PS Tips*

## Steps shared by all paper types

1. **Start.** Read all material; list missing information and every item the
   venue or journal requires. Write nothing yet.
2. **Plan (no paragraphs).** Main point in one sentence (CL.3); the conflict or
   gap (CL.4); 3-4 contributions, each tied to its supporting evidence; an
   outline with one line per paragraph and a page or word budget per section
   (PR.1); the figure and table plan. Wait for approval.
3. **Term list.** Method, module, dataset, split, label, metric names and main
   symbols, used identically everywhere (FM.1). Wait for approval.
4. **Draft the core sections** in the order for the paper type (below), one
   subsection per step.
5. **Update the outline** after the core sections; show only the changes,
   including changes to the contribution list.
6. **Draft the framing sections:** introduction, related work, discussion,
   conclusion, abstract, then title options (5 options, no overclaiming).
7. **Required items:** checklists, statements, keywords, highlights,
   declarations, appendix.
8. **Fit the limit** (conferences): suggest cuts in order of least loss
   (shorter sentences, merged paragraphs, combined floats, material moved to the
   appendix); never change the template; show the cuts before applying them.
   *source: MI-PS (conference step 16); LY.2*
9. **Revise structure and logic** only: order, flow, missing links, repetition,
   whether the first page tells the story. List the changes.
10. **Revise language** only: sentences, word choice, grammar, following
    `writing-rules.md`. No changes to numbers, results, or citations.
11. **Check:** anonymity (where required) and every citation (exists, correct,
    cited); then the final checklist in `venue-notes.md`, pass or fail with
    locations; then the remaining placeholders.
12. **After review:** rebuttal (conference) or response to reviewers (journal),
    using only the paper and new results the author provides; then
    camera-ready or the revised manuscript. See `venue-notes.md`.

## Core-section order by paper type

| Paper type | Core sections in drafting order | Type-specific notes |
|---|---|---|
| Conference | Method (problem setup, overview with `[FIGURE n: method overview]`, each component: what, how, why; long proofs to the appendix) → Experimental setup (short; full details in an appendix section) → Results (main, ablation, analysis; tables from the author's data; bold best, ↑/↓; state re-run vs copied baselines) | Introduction: motivation → gap → key insight → main result with the key number → contributions with section pointers; teaser figure if it suits the venue. Conclusion plus a Limitations section where required. *source: MI-PS conference* |
| Journal | Proposed method → Experimental setup → Results (report only; question, data, answer) | Separate Discussion; Conclusion and future work; title and keywords; cover letter; optional parts only if required. *source: MI-PS journal* |
| Dataset | Construction (sources, collection, preprocessing, annotation, quality control, splits; exact counts) → Statistics (from the author's numbers or code run on the author's CSV, with the code shown) → Benchmark (report only) → Data availability, licensing, maintenance | Related datasets with an approved comparison-table schema, `[CHECK]` for unconfirmed details; Ethics from the author's details only; a datasheet (Datasheets for Datasets questions) with `[TODO]` for gaps. *source: MI-PS dataset* |
| Survey | Data extraction table first (from full texts or the author's notes, never from titles) → Review methodology (systematic) → Background → Taxonomy and review (one category per step) → Datasets, benchmarks, metrics → Discussion → Open challenges | Check the plan before the conclusion; Conclusion before Introduction; a separate citation-revision pass. *source: MI-PS survey* |

## Tips for authors

- Send one step per message; long combined requests make tools skip rules.
- Work in the official template from the start and compile after each section.
- Check every number, summary, and citation yourself before submission.
- Declare AI use as the venue requires.

*source: MI-PS Tips*
