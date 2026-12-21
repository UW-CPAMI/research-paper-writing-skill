# Audit checklist

Every rule in `writing-rules.md` and `figures-tables.md` as a check, in the
order to apply them. **Lint** means `scripts/lint_paper.py` flags candidates
(confirm each by reading). **Read** means a human or model must read the
`.tex` source; **PDF** means the compiled PDF is needed.

Work from the top: story problems make sentence edits pointless.

## 1. Integrity (stop and report any failure)

| ID | Check | How |
|---|---|---|
| IN.1 | No invented data, results, citations, quotations, or paper details | Read |
| IN.2 | Placeholders listed; none left at submission | Lint |
| IN.3 | Numbers unchanged by any edit; suspected errors flagged, not fixed | Read |
| IN.5 | No hidden or white text; nothing addressed to reviewers or AI tools | Lint (error) |
| IN.6 | No fabricated figures or samples | Read |
| IN.8 | Contradicting or negative results reported | Read |
| IN.9 | AI use disclosed as the venue requires | Read + venue policy |
| IN.10 | Anonymous for double-blind review | Lint `--anon` + inspect PDF metadata, supplement, code |

## 2. Story and claims

| ID | Check | How |
|---|---|---|
| CL.1 | Readable by a non-expert; at most one new term | Read |
| CL.2 | Central contribution stated in 2-3 sentences in abstract and introduction | Read |
| CL.3 | Main point expressible as one declarative sentence | Read: write it down |
| CL.4 | A real conflict or gap that the work resolves | Read |
| CL.5 | Most experiments support the core claims, with essential baselines | Read |
| CL.6 | No overclaiming; "first", "largest", "SOTA" supported | Read |
| CL.7 | Methods, results, findings connected both ways | Read: list them side by side |
| CL.8 | Objective and contribution worded the same everywhere | Read |

## 3. Structure (and paper skeleton)

| ID | Check | How |
|---|---|---|
| Skeleton | Sections and budgets match the paper type in `paper-structures.md` and the venue | Read (word counts) |
| ST.1 | One point per paragraph | Read: one-line summary per paragraph |
| ST.2 | Topic sentence, support, concluding sentence | Read |
| ST.3 | Paragraph length; none under 3 lines | PDF |
| ST.4 | No zig-zag; parallel form | Read |
| ST.5 | No sentences that serve no purpose | Read |
| ST.6 | No method detail in the introduction | Read |
| ST.7 | Core contribution section long enough | Read |
| ST.8 | Failure cases shown | Read |
| ST.9 | Limitations with responses | Read |
| ST.10 | Conclusion beyond the abstract; ends on significance | Lint (info) + Read |
| ST.11 | Specific method and analysis titles | Read |
| ST.12 | No subsubsections or lone subsections | Lint |
| ST.13 | Abstract self-contained: no citations, within the limit | Lint + Read |
| CH.1 | Related work position fits the paper type | Lint (info) + Read |

## 4. Language

| ID | Check | How |
|---|---|---|
| LG.1 | Cuttable words cut | Read |
| LG.2 | No self-praise | Lint |
| LG.3 | No intensifiers | Lint |
| LG.4 | Verbs over nominalizations | Read |
| LG.5 | No errors, including captions | Read |
| LG.6 | Sentence length mixed, ~15-20 average, none above ~30 | Lint (info) |
| LG.7 | Common-belief claims cited | Lint |
| LG.8 | No AI-sounding words | Lint |
| LG.9 | Tense consistent per section (CH.5) | Read |
| LG.10 | No contractions | Lint |
| LG.11 | Abbreviations defined at first use | Read |
| LG.12 | "e.g.," and "i.e.," correct | Lint |
| LG.13 | One voice per paragraph; varied starts | Lint (info) + Read |
| LG.14 | One English variant | Lint |
| LG.15 | No judgmental words in abstract and results | Lint (abstract) + Read |
| LG.16 | Prior work criticized with care | Read |
| LG.17 | Exact numbers with units | Read |

## 5. Formatting

| ID | Check | How |
|---|---|---|
| FM.1 | Consistent forms (italics, names, hyphenation) | Lint |
| FM.2 | At most a couple of dashes; en dash for ranges | Lint |
| FM.3 | Bold and italic sparingly | Lint (info) |
| FM.4 | Sentence case in captions and headers | Lint (captions) |
| FM.5 | Consistent run-in paragraph headings | Read |
| FM.6 | Sensible precision (suggest, never change) | Lint (info) |
| FM.7 | Consistent number style | Lint (info) |
| FM.8 | Equations numbered; symbols defined | Lint (info) + Read |
| FM.9 | `\method` macro used | Read |

## 6. Figures and tables (`figures-tables.md`)

| ID | Check | How |
|---|---|---|
| FG.1-FG.2 | Scan test passes; every figure supports the main point | Read + PDF |
| FG.3-FG.4 | Sans-serif figure text close to caption size | PDF at 100% |
| FG.5-FG.6 | Concrete examples; samples for generative work; pseudocode | Read |
| FG.7-FG.12 | Simple core diagram; black strokes; no bold; balanced | PDF |
| FG.13-FG.16 | Round ticks; landscape; colorblind-safe; faint grid | PDF |
| FG.17 | No vertical table lines | Lint |
| FG.18-FG.22 | Row spacing; bold best only; ↑/↓; fair comparison; no repeated values | Read + PDF |
| FG.23-FG.25 | Captions open with the message; detailed; smaller; below | Read + PDF |
| FG.26-FG.29 | Full-width key figures; near first reference; all referenced; aligned | Lint (unreferenced) + PDF |
| FG.30 | Variety and rhythm | PDF |
| FG.31-FG.33 | Vector PDF; cropped; no generic AI look | Read (`\includegraphics` extensions) + PDF |

## 7. Citations and bibliography

| ID | Check | How |
|---|---|---|
| CI.1 | Each citation precise and the most relevant | Read |
| CI.2 | Every reference verified with a search tool | Lint (missing keys, fields) + verify |
| CI.3 | Coverage adequate for the paper type | Lint (info, below 30) + Read |
| CI.4 | Even density | Read |
| CI.5 | `\citet`/`\citep`; no "[12] show" | Lint |
| CI.6 | Bib format for the venue type (CH.9) | Lint (`--venue`) |
| CI.7 | No duplicates | Lint |
| CI.8 | Space before citations | Lint |
| CI.9 | Time order | Lint (info) |
| CI.10 | Soft citation colors | Read |
| CI.11 | Published, original sources | Lint (arXiv) + verify |
| CI.12 | Diverse groups cited | Read |

## 8. Layout and appendix (PDF, last)

| ID | Check | How |
|---|---|---|
| LY.1 | No widow lines or paragraphs | PDF |
| LY.2 | No early squeezing | Read |
| LY.3 | Floats near their text | PDF |
| LY.4 | No global template changes | Lint (conference mode) |
| AX.1-AX.3 | Appendix standards; no near-empty pages; `\newpage` use | PDF |
| AX.4 | Every appendix reference resolves | Lint (undefined refs) |
| AX.5-AX.8 | Text per section; real paragraphs; TOC if long; naming (CH.10) | Read + Lint (`--profile formal`) |
| AX.9 | Main paper stands alone | Read |

## 9. Venue and submission (`venue-notes.md`)

| ID | Check | How |
|---|---|---|
| Venue | Current call checked; required items present | Read + call for papers |
| SB.1 | Page limit filled exactly (conference) | PDF |
| SB.2 | Online abstract matches the PDF | Read |
| SB.3 | Comments off; no TODOs; source cleaned | Lint |
| Final | Final checklist in `venue-notes.md` passes | Read |

## 10. Optional style profile

Only when the author turned it on (`--profile formal`).

| ID | Check | How |
|---|---|---|
| FORMAL.1 | No first person | Lint |
| FORMAL.2 | No long dashes | Lint |
| FORMAL.3 | No stock connectors | Lint |
| FORMAL.4 | No "supplementary" wording in the main text | Lint |
| FORMAL.5 | No competitor names as recipes | Read |
| FORMAL.6 | Edits delivered as before/after blocks | Process |
