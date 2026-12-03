# Sources, Capability Tiers, and Fallbacks

All baseline sources below require no API keys, paid accounts, or custom
infrastructure.

## 1. Verified Free Sources

| Source | Best for | How to access | Notes |
| --- | --- | --- | --- |
| **Image search tool** | Direct meme image URLs, visual matching, captioned memes | Native host image search tool | Fastest path to verifiable direct image URLs. |
| **General web search** | Canonical names, origins, Reddit threads, obscure memes | Native host web search tool | Use `site:` operators for targeted precision. |
| **Know Your Meme** (`knowyourmeme.com`) | Exact retrieval, obscure memes, origins, canonical names | `site:knowyourmeme.com <query>` via web search | Authoritative meme encyclopedia; no public JSON API. |
| **Reddit** (`reddit.com`) | Situational humour, niche/dev memes (`r/memes`, `r/dankmemes`, `r/ProgrammerHumor`, `r/me_irl`, `r/AdviceAnimals`) | `site:reddit.com/r/<sub> <query>` via web search | Direct unauthenticated `.json` fetches often return `403`; prefer web search. |
| **Imgflip** (`imgflip.com`) | Iconic templates and captioned instances | `site:imgflip.com <query>` or `https://api.imgflip.com/get_memes` (top 100 templates, keyless JSON) | `i.imgflip.com` image URLs are clean and reliable. |
| **Memegen.link** (`api.memegen.link/templates/`) | Blank template discovery and Know Your Meme origin links | Keyless JSON API via `scripts/lookup_templates.py` | Returns template `name`, `blank` image URL, `example` URL, and `source` (often Know Your Meme). |

## 2. Optional Script: `scripts/lookup_templates.py`

When Python 3 and outbound HTTPS are available, run from the skill directory (or
pass its path; use `python` instead of `python3` on Windows where `python3` is a
Store alias):

```bash
python3 scripts/lookup_templates.py "<keywords>" --limit 8
```

This standard-library-only script queries `api.imgflip.com/get_memes` and
`api.memegen.link/templates/`, scores candidates locally by name and keywords,
deduplicates by normalized name, and prints JSON containing `query`, `matches`
(`name`, `image_url`, `source_url`, `provider`, `score`), and `errors`.

## 3. Capability Matrix

Select the highest tier available in the current session:

| Tier | Available capabilities | Strategy |
| --- | --- | --- |
| **Tier 1 (Full)** | Image search + Web search + Vision + optional Python 3 | Run image and web search in parallel, visually inspect top candidates within the cap, and use `scripts/lookup_templates.py` for templates. |
| **Tier 2 (Web-only)** | Web search + read-only web fetch (no image search or vision) | Use `site:knowyourmeme.com`, `site:imgflip.com`, and `site:reddit.com`; fetch promising pages when needed to extract verified image URLs. State that vision was unavailable and images were not visually inspected. |
| **Tier 3 (Image-only)** | Image search only (no web search) | Run multiple image search queries across visual and caption variations; rely on image titles, domains, and visual inspection when vision is available. |
| **Tier 4 (Shell-only)** | No web/image search tools, but Python 3 + outbound HTTPS available | Run `scripts/lookup_templates.py` for template lookups. State plainly that broader web, Reddit, and Know Your Meme search was unavailable. |
| **Tier 5 (Offline)** | No web, image, or network tools | State that live search tools are unavailable and offer likely canonical meme names or formats from memory labeled explicitly as *unverified leads* the user can search directly. |

## 4. Handling Blocked or Dead Sources

- On `403`, `429`, timeouts, or empty results from a source, switch immediately
  to an alternative source (e.g., direct Reddit fetch blocked → `site:reddit.com`
  via web search or `site:imgflip.com`).
- Never reconstruct or guess an image URL pattern (for example, do not invent
  `https://i.imgflip.com/<id>.jpg`). Keep only URLs returned verbatim by a tool.
