# Changelog

All notable changes to this project are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.0.1] - 2026-12-26

### Added

- `LICENSE` and `SECURITY.md` inside `skill/research-paper-writing/`, so a
  copied or installed skill folder carries both license texts and a security
  policy.
- A Claude Code plugin marketplace (`.claude-plugin/marketplace.json` and
  `.claude-plugin/plugin.json`), so the skill installs with
  `/plugin marketplace add UW-CPAMI/research-paper-writing-skill` and
  `/plugin install research-paper-writing@uw-cpami`.
- A README badge for the listing in
  [Awesome AI Plugins](https://github.com/hashgraph-online/awesome-ai-plugins#agent-skills)
  (Agent Skills section).

### Changed

- The release ZIP takes its license texts from the skill folder's `LICENSE`
  instead of separate `LICENSE.txt` and `LICENSE-CODE.txt` files.

## [1.0.0] - 2026-12-21

First public version.

### Added

- Agent Skill `research-paper-writing` with workflows for review, polishing,
  drafting, figures and tables, citations, submission, rebuttal, and
  camera-ready versions.
- Reference files: writing rules (IN, CL, ST, LG, FM, LY, CI, AX, AI, PR, SB,
  CH, and the optional FORMAL profile), figure and table rules (FG.1-FG.33),
  paper structures for conference, journal, dataset, and survey papers, venue
  notes, a drafting workflow, an audit checklist, a review report template,
  and a source key.
- `lint_paper.py` 1.0.0: a standard-library LaTeX linter with `--anon`,
  `--venue journal`, `--profile formal`, `--plain`, JSON output, and exit
  codes for CI.
- Full and compact system prompts, and copy-paste prompts for reviewing and
  drafting.
- Setup guides for Claude, ChatGPT, Gemini, Perplexity, DeepSeek, Groq, other
  agents, and manual use, checked on 2026-12-20.
- Example papers (clean and flawed) and a sample review.
- Build script for the uploadable ZIP, a link checker, tests, and CI.
