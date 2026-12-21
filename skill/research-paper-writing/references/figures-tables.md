# Figures and tables

Rules for figures, tables, and captions. Source tags are explained in
`sources.md`. Most of this file adapts the Princeton *Figure & Table Guide*
(`PF`), with additions from the MI guidelines and the reference papers.

## The scan test

**FG.1 Figures and captions carry the claims.** A reader should grasp the core
claims and conclusions by scanning the key figures and tables, at most glancing
at their captions, without reading body text. Many readers jump from the
abstract to the figures. *source: PF General Principle; Mensh2017 R7*

**FG.2 Every figure supports the main point.** Order figures by the narrative
and drop any figure that does not illuminate the thesis. Make figures while
doing the research, so they exist before writing starts. *source: Drake2025 S12; MI-J Figures and tables*

## Font

**FG.3 Sans-serif text.** Use Arial or Helvetica for all text in figures
(diagrams, plots, labels), unless you deliberately choose another clean font.
*source: PF Font*

**FG.4 Readable size.** Legends, ticks, titles, and labels should be close to
the caption size, slightly larger at most, never much smaller. Check in the
compiled PDF at 100% zoom; too-small text is the most common problem.
*source: PF Font; MI Figures and tables (readable when printed)*

## Content

**FG.5 Show concrete examples** of data, environments, and outputs, especially
for data-centric work. Generative vision work must show generated samples.
*source: PF Content*

**FG.6 Pseudocode for the core algorithm.** A few lines of pseudocode or real
code often explain a method better than prose. *source: PF Content; MI-C Method (algorithm box)*

## Diagrams

**FG.7 One simple core-idea figure.** Show only the key steps; put the full
pipeline in a later figure or the appendix. Do not pack every component into one
diagram. *source: PF Diagrams*

**FG.8 Side-by-side comparison** (previous approach vs this work) makes the
difference immediate. *source: PF Diagrams*

**FG.9 Black by default.** Text, borders, and arrows default to pure black; gray
is for secondary elements and must not be the darkest color. *source: PF Diagrams*

**FG.10 No bold in diagrams,** except a few specific words. *source: PF Diagrams*

**FG.11 Balanced density.** Not too sparse or crowded; arrows roughly fill the
gap between boxes; text fits its box on at least two sides. *source: PF Diagrams*

**FG.12 Clean strokes.** Thin black borders on boxes; thin, sharp, pure black
arrows; colored background blocks instead of extra dividing lines; dark boxes
with white text are an option. Large boxes close on all four sides, even across
pages. *source: PF Diagrams*

## Plots

**FG.13 Round tick values** set by hand (30, 50, 70), not values derived from the
data range. *source: PF Plots*

**FG.14 Landscape shape** for line and scatter plots; avoid square and portrait.
*source: PF Plots*

**FG.15 Deliberate colors.** Iterate on the palette; PF suggests #483e8c,
#1b76d2, #dc8969. Use colorblind-safe palettes; avoid red-green heatmaps
(blue-orange works better). *source: PF Plots; MI Figures and tables*

**FG.16 Faint dashed grid lines** help read values. Bars have sharp corners.
*source: PF Plots*

`assets/plot_template.py` applies FG.3, FG.4, and FG.13-FG.16.

## Tables

**FG.17 No vertical lines.** **(lint)** *source: PF Tables*

**FG.18 Room between rows;** equal widths for numeric columns, headers centered
over their numbers. *source: PF Tables*

**FG.19 Bold only the best result per column,** not rows or headers. Show
metric direction (↑/↓). Underline the second best only in main comparison
tables, if at all (see CH.7 in `writing-rules.md`). *source: PF Tables; MI-C Figures and tables*

**FG.20 Fair comparisons.** Use the same data, splits, and metrics for every
method, report mean ± standard deviation over runs where the venue expects it,
and state whether baseline numbers were re-run or copied from papers.
*source: MI-C Experiments; MI-C Final Checklist*

**FG.21 Tables for exact values, figures for trends.** Results that fit in one or
two lines can stay in the text. *source: MI-J Figures and tables; Ecarnot2015 §3.3*

**FG.22 Do not repeat table values in the text;** point out only the key
numbers. *source: MI-C Experiments; MI-J Results; Ecarnot2015 §3.3*

`assets/example_good_table.tex` and `example_bad_table.tex` show FG.17-FG.19
and FM.4. `assets/preamble.tex` has the `x` column type, `\tablestyle`, and
`\shline` macros.

## Captions

**FG.23 Open with the message.** The first sentence is a full sentence (subject
and verb) that states the main message and could serve as the figure title.
Then give the details needed to read the figure without the text: units,
metrics, settings, error bars, statistical tests. *source: MI Figures and tables; Drake2025 S12; Mensh2017 R7*

**FG.24 Detailed captions for key results.** Never a one-line caption for a core
result. Read in order, the caption topic sentences should summarize the
narrative. *source: PF Captions; Drake2025 S12*

**FG.25 Smaller than body text** (for example `\captionsetup{font=footnotesize}`)
if the venue allows it; captions go below the float unless the venue says
otherwise; adjust the space above and below captions. *source: PF Captions*

## Layout

**FG.26 Key figures full width;** one row conveys one concept. Less important
plots may share a row; use `wrapfigure` if a row cannot be filled. *source: PF Layout*

**FG.27 Near the first reference.** Within half a page of where a figure is
first referenced (early framing figures may come first). *source: PF Layout*

**FG.28 Reference every figure and table, in order.** **(lint, unreferenced)**
*source: PF Layout; MI Figures and tables*

**FG.29 Symmetry.** Center the gap between side-by-side figures on the page;
align subfigures so their visual centers and caption first lines are level.
*source: PF Layout*

## Variety and rhythm

**FG.30 Vary and interleave.** Mix figure types and table sizes; interleave
figures and tables through the paper; rarely leave a page without a float.
Do not force variety. *source: PF Variety & Rhythm*

## Tools and export

**FG.31 Vector PDF** for plots and diagrams; raster only for photos and generated
samples. Crop white space (`bbox_inches='tight'`, `pdfcrop`). *source: PF Tools & Export*

**FG.32 Diagrams in code.** HTML/CSS or Python with a coding agent is easy to
iterate and share; export HTML with the browser's print-to-PDF so the result
stays vector. Ask for 3-4 layout options at once and pick one. *source: PF Tools & Export*

**FG.33 Avoid the generic AI-generated look:** bold text, ALL-CAPS labels, gray
lines and text, shadows. Do not rely on text-to-image models for scientific
figures. *source: PF Tools & Export*

## Typical figure and table sets by paper type

| Paper type | Typical set | Source |
|---|---|---|
| Conference | Teaser figure (page 1), method overview, main results table, ablation table, one analysis or qualitative figure | MI-C Figures and tables |
| Journal | Architecture or pipeline figure, main results and comparison tables, ablation, analysis plots, qualitative results and failure cases | MI-J Main Structure |
| Dataset | Construction pipeline, real examples per category, distribution plots; tables comparing datasets, statistics, annotation agreement, benchmark results | MI-D Figures and tables |
| Survey | Taxonomy figure, PRISMA flow diagram (systematic reviews), optional timeline and concept map; tables comparing surveys, methods, datasets, reported results (with the source of every number) | MI-S Figures and tables; NRBioeng2024 |

For surveys, make original figures; if a figure from another paper is reused,
cite it and get permission. *source: MI-S Figures and tables*
