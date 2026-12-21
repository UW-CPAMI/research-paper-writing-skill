# DeepSeek

*Checked on 2026-12-20 against the documentation linked below.*

DeepSeek does not load `SKILL.md` folders. Use the system prompt through the
API, or paste it into a chat.

## API (OpenAI-compatible)

- Base URL: `https://api.deepseek.com` (OpenAI format). An Anthropic-format
  endpoint is also offered at `https://api.deepseek.com/anthropic`.
- Models named in the docs: `deepseek-flash` and `deepseek-v4-pro`.
- Pass the prompt as a message with the role `system`.

```python
# pip install openai
import os, pathlib, re
from openai import OpenAI

prompt_md = pathlib.Path("prompts/system-prompt-full.md").read_text(encoding="utf-8")
system_prompt = re.search(r"````markdown\n(.*?)\n````", prompt_md, re.S).group(1)

client = OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"], base_url="https://api.deepseek.com")
paper = pathlib.Path("main.tex").read_text(encoding="utf-8")

reply = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Review this conference paper (double-blind, 8 pages).\n\n" + paper},
    ],
)
print(reply.choices[0].message.content)
```

For long papers, send one section per request, as the prompts in
[`prompts/drafting-prompts.md`](../prompts/drafting-prompts.md) suggest.
Keep API keys in environment variables, never in files you commit.

## Chat app

This project could not check the DeepSeek chat app's features (the page did
not load for automated checks), so this guide does not claim that it offers
custom instructions or file uploads. A route that works in any chat: paste the
text inside the block in
[`prompts/system-prompt-compact.md`](../prompts/system-prompt-compact.md) as
your first message, followed by "Confirm you will follow these rules," then
send your paper section by section. Re-paste the prompt when you start a new
chat.

## Documentation

- DeepSeek API, first call: https://api-docs.deepseek.com/
