# Venue notes

Venue rules change every year. **Always read the current call for papers,
author guide, template, and AI-use policy before relying on anything here.**
Nothing in this file replaces them. *source: MI-C Scope; PW LLM.2*

## Conference vs journal at a glance

| Aspect | Conference | Journal |
|---|---|---|
| Length | Strict page limit; fill it exactly (PW SUB.1) | Limits on abstract and keywords, not always on total length (MI-J Scope) |
| Review | Mostly double-blind, fast, one round plus rebuttal (MI-C) | Single- or double-anonymized; usually one or more revision rounds (MI-J) |
| Related work | Usually before the conclusion (CH.1) | Usually after the introduction (CH.1) |
| Discussion | Usually none; "Conclusion and Discussion" works (PW S.10; MI-C) | Separate Discussion section (MI-J) |
| Bibliography | Short venue names, no pages (CH.9) | Journal citation style (CH.9) |
| Extra items | Checklists, statements, Limitations where required | Highlights, graphical abstract, declarations, cover letter |

## Conference venue snapshot (verify before use)

The table below is copied from MI-C v1.0 (October 2026), which describes the
2026-2027 calls for papers. **It has not been re-verified by this project and
may already be out of date.** Use it to know what to look for, then confirm
every item in the current call. *source: MI-C Venue Quick Reference*

| Venue | Main text limit | Not counted | Must include |
|---|---|---|---|
| NeurIPS | 9 pages | References, appendix, checklist | NeurIPS Paper Checklist (desk rejection if missing) |
| ICML | 8 pages (+1 at camera-ready) | References, impact statement, appendix | Impact statement |
| ICLR | 9 pages (10 at camera-ready) | References, appendix, statements | AI use statement (2027); ethics and reproducibility statements recommended |
| AAAI | 7 pages | References, reproducibility checklist | Reproducibility checklist after the references |
| IJCAI | 7 pages + up to 2 pages of references | Technical appendix (separate file) | Optional ethics statement |
| CVPR, ICCV, WACV | 8 pages | References | Separate supplementary file; one-page rebuttal |
| ECCV | 14 pages (LNCS) | References | No appendix in the main paper; one-page rebuttal |
| BMVC | 14 pages | References | Separate supplementary file |
| ACL, EMNLP, NAACL, EACL (ARR) | Long 8, short 4 (+1 at camera-ready) | References, Limitations, ethics, appendix | Limitations section (desk rejection if missing); Responsible NLP checklist |
| COLING | Long 8, short 4 | References, Limitations, appendix | Limitations section |
| KDD | 8 pages (9 at camera-ready) | References, appendix | AI use disclosed in the submission form |
| SIGIR | 9 pages including appendix (+1 at camera-ready) | References | ACM CCS concepts and keywords |
| CoRL | 8 pages including Limitations (9 at camera-ready) | References, acknowledgements, appendix | Limitations section; video encouraged |
| ICRA, IROS | ICRA 2027: 8 pages including references | Nothing (video is a separate attachment) | At least 3 keywords from the conference list; video up to 180 seconds |
| MICCAI | 8 pages + up to 2 pages of references (LNCS) | References (2 pages) | Data use declaration; novelty statement (500 characters); supplementary only for videos |

## Anonymity (double-blind venues)

*source: MI-C Anonymity; MI-J Submission and Revision*

- Remove author names, affiliations, acknowledgements, funding, and grant
  numbers; add them only at camera-ready.
- Cite your own earlier work in the third person ("Smith et al. [4] showed"),
  not "in our previous work [4]".
- Share code only through anonymous links or an anonymized archive; no links
  that reveal the authors.
- Check supplementary files, videos, code, file paths, and PDF metadata for
  names.
- Follow the venue's preprint policy; do not name the venue in an arXiv version
  during review.
- Use the official template without changes; wrong margins, fonts, or spacing
  can lead to desk rejection.
- For double-anonymized journals, put author details, acknowledgements, and
  funding on a separate title page.

Run `lint_paper.py --anon` and then inspect what a script cannot see (PDF
metadata, supplementary archives, videos).

## Conference items (as the venue requires)

*source: MI-C Venue-Specific Items*

- **Checklists** (for example the NeurIPS Paper Checklist, AAAI reproducibility
  checklist, ARR Responsible NLP checklist): answer every question honestly
  with a short justification. "No" with a good reason is acceptable; mark
  `[CHECK]` where unsure. Wrong or missing answers can lead to desk rejection.
- **Impact or ethics statement:** possible misuse, bias, privacy, use of human
  data, ethics approval or consent.
- **Reproducibility statement:** point to the sections, appendix, and
  anonymized code that support reproduction.
- **AI use statement:** how AI tools were used in writing, coding, or the
  method; AI tools cannot be authors.
- **Keywords and subject areas** (ACM CCS concepts; conference keyword lists).
- **Venue-specific statements** (MI-C names MICCAI's data use declaration and
  novelty statement) and optional **videos**, short and anonymous.
- **Appendix:** proofs, full implementation details, hyperparameters, compute,
  extra results, extended related work; label sections A, B, ... and point to
  each from the main text.

## Journal items (only what the journal requires or allows)

*source: MI-J Optional Sections; MI-D and MI-S Optional Sections*

Use the journal's exact headings and positions.

- **Highlights:** 3-5 bullets of at most 85 characters each (MI-J cites this for
  Elsevier); one point per bullet; no abbreviations. Show the character count.
- **Graphical abstract:** the main idea as a simple flow; large labels; readable
  at small size; separate file.
- **Nomenclature or abbreviations list**, alphabetical, with units for symbols.
- **Acknowledgements** (30-100 words): people and institutions who helped but
  are not authors.
- **Funding statement:** funder name and grant number exactly as given by the
  funder, or a no-funding statement.
- **Author contributions (CRediT roles)**, in the format the journal asks.
- **Competing interests**, or a none statement.
- **Ethics statement:** committee and approval number, consent, anonymization,
  dataset licenses; "Not applicable" when no human or animal data were used.
- **Data and code availability:** repository links or DOIs and licenses, or the
  reason they cannot be shared and how to request access.
- **Declaration of generative AI use:** the tool, the purpose, and that the
  authors reviewed the output and take responsibility. Dataset papers must also
  describe any AI used to collect, generate, filter, or annotate data in the
  construction section (MI-D).
- **Appendix** (labeled A, B, ...; equations numbered A.1) and
  **supplementary material** (the paper must be understandable without it).
- **Author biographies** where required (MI-J names IEEE Transactions).
- Dataset papers in data journals may need a **specifications table** and
  **value of the data** bullets (MI-D). Long surveys may need a **table of
  contents**, **glossary**, **text boxes**, and a **review protocol** link
  (MI-S).

## Submission and revision (journals)

*source: MI-J Submission and Revision; MI-D Submission and Revision*

- **Files:** manuscript, cover letter, and every required item. Declare
  preprints and related papers under review if asked.
- **Cover letter (250-400 words):** title and article type; the problem and
  main contribution in 2-3 sentences; fit with the journal's scope; originality
  and approval by all authors; do not repeat the abstract. Dataset papers say
  where reviewers can access the data and code.
- **Suggested reviewers (if asked):** 3-5 experts from different institutions
  and countries, without conflicts of interest.
- **Response to reviewers:** thank briefly; answer every comment point by point
  (quote, respond, describe the change and its location); be polite and give
  evidence; mark changes as the journal asks; re-check every number, figure,
  and reference after revising. If data change, release a new version and
  update every affected number (MI-D).

## After a conference decision

*source: MI-C After Submission; MI-PS (conference steps 21-22)*

- **Rebuttal:** group and rank each reviewer's main concerns; answer the main
  concerns first with evidence from the paper or new results the author
  provides; add new experiments only when reviewers asked for them; stay
  anonymous and within the limit (MI-C notes a one-page PDF without links for
  the CVPR family, and point-by-point replies on OpenReview venues).
- **Camera-ready:** add authors, affiliations, acknowledgements, funding, and the
  public code link; use any extra page for the reviewers' main comments; follow
  the final formatting and copyright instructions; list every change.

## Final checklist (before any submission)

*source: MI-C/MI-J/MI-D/MI-S Final Checklist; PW SUB.1-SUB.3*

- Official template unchanged; page or length limits met.
- Fully anonymous where required, including links, code, and PDF metadata.
- Every required item present (checklist, Limitations, statements,
  declarations).
- Every number in the abstract, introduction, conclusion, and text matches the
  tables exactly (for datasets: the released version).
- The same main contribution in the title, abstract, introduction, and
  conclusion; every claimed contribution supported by a result.
- Every method has a result and every result a described method.
- Baselines compared fairly on the same data, splits, and metrics.
- Every citation exists, is correct, and appears in the reference list, and
  every listed reference is cited.
- Notation and terms identical in equations, text, figures, and tables.
- No hidden text or prompt injection; no placeholder left (or each one listed
  for the author).
- Spelling and grammar checked in one English variant.
