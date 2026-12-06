# meme-finder

The meme-finding skill for any AI assistant. Give it a vague memory, a visual
description, a mangled caption, or just a situation you need a meme for, and it
finds existing memes on the web — the real, existing image with a working source
link — instead of inventing one.

Install by copying the `meme-finder` folder into the skills directory your host
reads — `SKILL.md`, `references/`, and `scripts/` travel together as the skill.
Python 3 is optional and only used for live template lookups if it's available.
This page explains it and is not part of the install.

## When it triggers

- "find that meme with the dog in the burning room saying it's fine"
- "what's the meme where the guy says …" (even if you remembered the caption
  wrong)
- "give me a meme for pushing to production on Friday"
- "I need a recognizable template for someone ignoring the simple solution"

It finds existing memes and templates. It does not generate new meme images,
edit pictures, or make custom captioned graphics.

## What it does

| Rule | What it enforces |
| --- | --- |
| Reads intent, not keywords | Parses the emotional intent, sarcasm, and visual cues behind your description — "guy sweating over two buttons" resolves to the Two Buttons / Daily Struggle meme, not a literal search for sweaty men. |
| Three modes | Classifies your request as exact retrieval (you remember a specific meme), situational discovery (you want a meme for a moment), or template discovery (you want a blank format), and searches accordingly. |
| Searches iteratively | Runs several queries across Know Your Meme, Reddit, Imgflip, and image search, then refines with the canonical name it discovers — it never settles for the first result. |
| Uses free, keyless sources | Know Your Meme, Reddit via web search, Imgflip, and Memegen.link. An optional bundled script checks live template registries when Python 3 is available. |
| Inspects before showing | When your agent can view images, it checks the actual captions and layout on candidates, drops blurry thumbnails, merch listings, and reposts, and ranks up to 5 clean matches. |
| Shows its sources | Every match carries a direct image URL and source link pulled verbatim from a search result — never a constructed or guessed URL. |
| Distinguishes exact from close | Labels each match Exact, Possible exact, or Approximate, and says what matches and what differs when you asked for a specific remembered meme. |
| Reports honestly | If nothing good turns up, it says so, summarizes what it searched, and suggests 1–2 concrete clues (year, medium, visual detail) to narrow it down. With no search tools available, it says so and offers unverified leads rather than pretending to search. |

## Requirements

| Need | Why |
| --- | --- |
| Web or image search access | The actual meme discovery happens through your agent's search tools |
| Vision (optional) | Verifying embedded captions and visual layout on candidate images; without it, matches are verified from source text only and the response says so |
| Python 3 (optional) | Running the bundled `scripts/lookup_templates.py` for live Imgflip and Memegen.link template lookups |

No API keys, accounts, or package installs. The bundled script uses only
Python's standard library.

## Safety

- It only finds and links existing memes — it never generates images or edits
  pictures.
- Every URL in a response must have come from a tool result in that run; a
  missing match is reported honestly rather than padded with filler.
- Image inspection is used only to check captions, templates, quality, and
  humour — it never identifies private individuals or infers personal traits
  from people in images.
- When your agent has a controllable browser, simple "verify you're human" walls
  are cleared on your behalf as your proxy. Hard CAPTCHAs are not solved — the
  search reroutes to keyless sources (Know Your Meme, Imgflip, the bundled
  template lookup) and the response says which happened.

## Related

- [User guide](README.md) — choose a skill and what it needs
- [Getting skills](getting-skills.md) — ask your agent or copy a folder
- [Invoking skills](invoking.md) — how to call it in your host
- [Skills reference](../skills/README.md) — the catalog rules behind every skill
