# Using the guidance without an AI tool

Everything in this repository works by hand: the rules are plain Markdown and
the linter is a single Python file with no dependencies.

## 1. Run the linter

Requires Python 3.8 or newer; nothing to install.

```bash
git clone https://github.com/UW-CPAMI/research-paper-writing-skill.git
cd my-paper/
python3 ../research-paper-writing-skill/skill/research-paper-writing/scripts/lint_paper.py main.tex
```

Common options:

| Option | Use |
|---|---|
| `--anon` | Double-blind checks (names, "our previous work", identifying links, acknowledgments) |
| `--venue journal` | Keep page and volume fields in the bibliography; skip conference-only checks |
| `--profile formal` | Optional strict style: no first person, no long dashes, no stock connectors |
| `--bib refs.bib` | Name the bibliography files when `\bibliography{}` cannot be found |
| `--format json` | Machine-readable output |
| `--fail-on warn` | Exit with status 1 on warnings (for CI or a pre-commit hook) |
| `--plain` | Word-level checks on a Markdown or text file |

Every finding has a severity (`error`, `warn`, `info`), a location, and a rule
ID. Look up the rule in `skill/research-paper-writing/references/` and decide;
a finding is a candidate, not a verdict. See
[`examples/`](../examples/) for a clean paper and one with planted problems.

## 2. Work through the checklist

Open
[`audit-checklist.md`](../skill/research-paper-writing/references/audit-checklist.md)
and go through it in order. Each row says whether the linter checks the rule
(Lint), you check it by reading (Read), or on the compiled PDF (PDF). Do layout
last.

## 3. Use the structure for your paper type

[`paper-structures.md`](../skill/research-paper-writing/references/paper-structures.md)
gives section skeletons, budgets, and drafting orders for conference, journal,
dataset, and survey papers.
[`venue-notes.md`](../skill/research-paper-writing/references/venue-notes.md)
has the anonymity rules, required items, and the final checklist.

## 4. Automate the linter (optional)

In a GitHub repository holding your paper, a workflow step such as:

```yaml
- run: python3 tools/lint_paper.py main.tex --anon --fail-on error
```

(with `lint_paper.py` copied to `tools/`) fails the build on errors such as
undefined citations or references, duplicate bibliography keys, or hidden
text.
