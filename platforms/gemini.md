# Google Gemini (Gemini app, Antigravity, Gemini CLI)

*Checked on 2026-12-20 against the documentation linked below. Menus change;
if a step does not match, follow the linked page.*

**Note on Gems.** Google is moving Gems to skills. For personal accounts
(18 and over), Gems became read-only on November 17, 2026 and were removed on
December 17, 2026. Workspace business, enterprise, and non-profit accounts
keep Gems until March 2027, and education accounts until June 2027.

## Gemini app: upload the skill

**Requirements.** Signed in, 18 or over. Uploading works in the Gemini web app
and the Gemini app on Mac; uploaded skills are also available in the mobile
app. Google says skills will soon expand to work and school accounts.

1. Download `research-paper-writing.zip` from the
   [latest release](https://github.com/UW-CPAMI/research-paper-writing-skill/releases/latest).
2. At gemini.google.com, open **Customize > Skills > Create > Upload**.
3. Select the ZIP (or the unzipped `research-paper-writing` folder). It must
   contain `SKILL.md` in its main folder; it does. The limits (lowercase
   hyphenated name, 100 MB total) are met.
4. Make sure the skill is active (up to 100 skills can be active at once),
   then attach your paper and ask for a review.

Gemini does not support scripts that need internet access. The linter needs
none, but whether Gemini runs bundled scripts is not stated; if it does not,
the rules still apply by reading.

## Workspace accounts that still use Gems

Until your account moves to skills: **Settings > Gems > New Gem**. Paste the
text inside the block in
[`prompts/system-prompt-full.md`](../prompts/system-prompt-full.md) as the
instructions, and add the files in `skill/research-paper-writing/references/`
under **Knowledge > Add files**. Save.

## Antigravity (IDE and CLI)

Antigravity supports Agent Skills. Copy the skill folder into one of:

- `<workspace>/.agents/skills/research-paper-writing/` (one project)
- `~/.gemini/config/skills/research-paper-writing/` (all projects)
- `~/.agents/skills/research-paper-writing/` (all projects)

Run `/skills reload` in a session after adding it. Each skill becomes a slash
command, here `/research-paper-writing`. Antigravity preloads at most 24 KB
of a skill body; this `SKILL.md` is about 11 KB.

## Gemini CLI

Gemini CLI was replaced by Antigravity CLI on June 18, 2026 for unpaid-tier
and Google One users. If you still use Gemini CLI, copy the folder to
`~/.gemini/skills/` or `~/.agents/skills/` (user) or `.gemini/skills/` or
`.agents/skills/` (workspace), then check with `/skills list`:

```bash
git clone https://github.com/UW-CPAMI/research-paper-writing-skill.git
mkdir -p ~/.agents/skills
cp -r research-paper-writing-skill/skill/research-paper-writing ~/.agents/skills/
```

`gemini skills install <git URL>` also exists, but this repository keeps the
skill in a subfolder, so copying the folder is the reliable route.

## Documentation

- Create and manage skills in Gemini Apps: https://support.google.com/gemini/answer/17094296
- Transition from Gems to skills: https://support.google.com/gemini/answer/18560919
- Antigravity Agent Skills: https://antigravity.google/docs/skills
- Gemini CLI Agent Skills: https://geminicli.com/docs/cli/skills/
