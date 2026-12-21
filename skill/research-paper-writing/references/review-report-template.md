# Review report template

Use this structure when reporting an audit. Keep it factual: every issue has a
location, a rule ID with its source, and a concrete fix. Never change numbers;
flag them. See `examples/sample-review.md` in the repository for a filled-in
example.

```markdown
# Review: <paper title or file>

Target: <venue and year, track> | Type: <conference / journal / dataset / survey>
Double-blind: <yes / no> | Linter: `lint_paper.py <args>` (<n> error, <n> warn, <n> info)
Not checked: <e.g., compiled PDF not provided, so layout rules LY.* and FG.3-FG.4 were skipped>

## Verdict
<2-4 sentences: is the central contribution clear, are claims supported, what
must change before submission.>

## Highest-impact issues (fix first)
1. **<Short title>** (<rule ID>; source: <tag>), <location>.
   <Why it matters in one or two sentences.>
   - before: <original text>
   + after:  <suggested text>
2. ...
(3-5 items, story and integrity before language.)

## Section by section
### Abstract
- [<rule ID>] <location>: <issue>. Suggestion: <...>
### Introduction
- ...
(Only sections with findings.)

## Figures and tables
- [<FG ID>] <Figure/Table n>: <issue>. Suggestion: <...>

## Citations and bibliography
- [<CI ID>] <key or location>: <issue>. Verified with: <tool or "not verified, [CHECK]">

## Confirmed linter findings
| Rule | Location | Finding | Action |
|---|---|---|---|
| LG.2 | main.tex:42 | self-praising word "novel" | replace with a specific claim |

Linter findings dismissed after reading (false positives): <list with reason>.

## Numbers to check (not changed)
- <location>: <the number and why it looks inconsistent>

## Placeholders still in the text
- <[TODO: ...] at location>

## Next steps
- <ordered list>
- Run a second review in a fresh session or with another model (AI.5).
```

Before/after blocks:

```text
[LG.1, LG.3] Sec. 3, para 2 (source: PW L.1; MI Sentences and style)
- before: In order to further improve robustness, we clearly see that ...
+ after:  To improve robustness, ...
```
