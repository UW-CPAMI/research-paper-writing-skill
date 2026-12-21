# Groq (GroqCloud)

*Checked on 2026-12-20 against the documentation linked below. The model list
changes; check the models page before choosing one.*

Groq serves open models through an OpenAI-compatible API. It does not load
`SKILL.md` folders; use the system prompt.

## Playground (no code)

1. Open the [Playground](https://console.groq.com/playground).
2. Paste the text inside the block in
   [`prompts/system-prompt-full.md`](../prompts/system-prompt-full.md) into
   the **System** field ("Enter system message (Optional)").
3. Choose a production model, paste a section of your paper as the user
   message, and run.

## API

- Base URL: `https://api.groq.com/openai/v1`
- System prompt: a message with the role `system`.
- Example production model: `llama-3.3-70b-versatile`. Current IDs are on
  the [models page](https://console.groq.com/docs/models) (also available from
  `https://api.groq.com/openai/v1/models`).

```python
# pip install openai
import os, pathlib, re
from openai import OpenAI

prompt_md = pathlib.Path("prompts/system-prompt-full.md").read_text(encoding="utf-8")
system_prompt = re.search(r"````markdown\n(.*?)\n````", prompt_md, re.S).group(1)

client = OpenAI(api_key=os.environ["GROQ_API_KEY"], base_url="https://api.groq.com/openai/v1")
section = pathlib.Path("sections/intro.tex").read_text(encoding="utf-8")

reply = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Polish this introduction. Suggestions only.\n\n" + section},
    ],
)
print(reply.choices[0].message.content)
```

Context windows differ by model; send one section per request for long
papers. Keep API keys in environment variables.

## Documentation

- OpenAI compatibility: https://console.groq.com/docs/openai
- Text chat (system messages): https://console.groq.com/docs/text-chat
- Models: https://console.groq.com/docs/models
- Quickstart: https://console.groq.com/docs/quickstart
