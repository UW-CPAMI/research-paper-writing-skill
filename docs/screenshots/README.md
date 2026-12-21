# Screenshots

These are the images planned for the [install guide](../../README.md#install-it).
Each one shows one step. Save each image here under the name given, as PNG,
about 1200 to 1600 pixels wide.

Before you add a screenshot, crop or blur anything personal: your name,
avatar, email address, chat history, other skills, and organization names.

## Claude on the web

| File | Shows |
|---|---|
| `claude-01-capabilities.png` | **Settings > Capabilities** with **Code execution and file creation** switched on |
| `claude-02-skills-page.png` | **Customize > Skills**, with the **+** button visible |
| `claude-03-remove-old.png` | The **⋯** menu of an older skill, with **Delete** highlighted |
| `claude-04-upload.png` | The **Upload a skill** dialog with `research-paper-writing.zip` selected |
| `claude-05-enabled.png` | `research-paper-writing` in the list with its switch on |
| `claude-06-chat.png` | A chat where the skill is in use on an attached `main.tex` |

## Claude Code in VS Code

| File | Shows |
|---|---|
| `vscode-01-install.png` | The terminal after the `git clone` and `ln -s` commands |
| `vscode-02-skills.png` | `/skills` in the Claude Code panel, listing `✔ research-paper-writing` |
| `vscode-03-review.png` | Claude Code reviewing a LaTeX project and running the linter |

## Gemini on the web

| File | Shows |
|---|---|
| `gemini-01-skills-page.png` | **Customize > Skills** with the **Create** button |
| `gemini-02-upload.png` | **Create > Upload** with the ZIP selected |
| `gemini-03-active.png` | The skill in the list, active |

## Adding them to the guide

Once a file is here, add it under its step in the README, for example:

```html
<img src="docs/screenshots/vscode-02-skills.png" alt="The /skills list in Claude Code showing research-paper-writing" width="720">
```

Write `alt` text that says what the image shows, so the guide still works
for readers who cannot see it.
