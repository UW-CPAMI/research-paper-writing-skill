# Security policy

This folder is the `research-paper-writing` Agent Skill from
https://github.com/UW-CPAMI/research-paper-writing-skill.

## What the skill can do on your computer

- **SKILL.md and `references/`** are instructions and reference text for an
  AI assistant. They contain no code.
- **`scripts/lint_paper.py`** is the only script the skill asks an assistant
  to run. It uses the Python standard library only. It reads the `.tex`,
  `.bib`, `.md`, or `.txt` files you name, plus the files they pull in with
  `\input`, `\include`, `\bibliography`, or `\addbibresource`. It prints a
  report. It does not write or change files, run other programs, or use the
  network.
- **`assets/plot_template.py`** is an example plotting script that needs
  matplotlib. Nothing runs it unless you do.
- The skill collects no data and sends nothing anywhere.

## Supported versions

Security fixes go into the latest release and the `main` branch.

## Reporting a vulnerability

Please do not put the details of a vulnerability in a public issue.

1. Open an issue at
   https://github.com/UW-CPAMI/research-paper-writing-skill/issues titled
   "Security report". Give no details, only that you have something to report.
2. The maintainer (@rezwanh001) will reply there within 7 days to arrange a
   private way to send the details.

Examples of what to report: instructions in the skill that could lead an
assistant to run unsafe commands or leak a user's files. Or a way to make the
linter do more than read and report.
