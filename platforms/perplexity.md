# Perplexity (Projects and Skills)

*Checked on 2026-12-20 against the documentation linked below. Menus change;
if a step does not match, follow the linked page.*

Perplexity renamed Spaces to Projects. Two routes work: upload the skill, or
set up a Project with the compact prompt.

## Option A: upload the skill (plans that include Computer)

Skills are available on the web and in the Perplexity apps on every plan that
includes Computer.

1. Download `research-paper-writing.zip` from the
   [latest release](https://github.com/UW-CPAMI/research-paper-writing-skill/releases/latest).
2. In the sidebar, open **Plugins > Installed > Skills > Add custom >
   Upload plugin or skill**, and select the ZIP. Perplexity accepts a ZIP with
   `SKILL.md` at its root, up to 20 MB and 100 files; this ZIP qualifies.
3. To limit the skill to one Project, upload it under
   **Project settings > Skills** instead.

## Option B: a Project with instructions and files

1. Hover over **Projects** in the sidebar and select **+** (Create project).
2. In **Project settings > General**, paste the text inside the block in
   [`prompts/system-prompt-compact.md`](../prompts/system-prompt-compact.md).
   Project instructions allow up to 8,000 characters; the compact prompt is
   about 5,300. (The full prompt is too long for this field.)
3. Add the files in `skill/research-paper-writing/references/` to the Project.
   Projects hold up to 10,000 files and 5 GB, with no file-type restriction.
4. Ask in the Project, attaching your paper or pasting a section.

When Perplexity checks a citation by searching the web, still confirm each
reference yourself (rule CI.2).

## Documentation

- What is a skill?: https://www.perplexity.ai/help-center/en/articles/2026102602-what-is-a-skill
- What are Projects?: https://www.perplexity.ai/help-center/en/articles/10352961-what-are-projects
