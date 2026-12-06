# meme-finder

The catalog's meme-retrieval skill: it finds existing internet memes from
natural-language descriptions, vague memories, misremembered captions, visual
descriptions, situations, or intended humour, without generating new images or
requiring API keys. Canonical instructions:
[`SKILL.md`](../../.agents/skills/meme-finder/SKILL.md); human page:
[`docs/users/meme-finder.md`](../../docs/users/meme-finder.md).

## Skill folder shape

```text
.agents/skills/meme-finder/
├── SKILL.md                               # capability check, mode routing, search & visual rules, safety, checklist
├── references/
│   ├── search-strategy.md                 # 4-dimension decomposition, mode tactics, iterative loop, dedup/ranking
│   ├── sources-and-fallbacks.md           # keyless sources, lookup_templates.py usage, Tiers 1–5, blocked-source handling
│   └── visual-and-output-guide.md         # 4 visual evaluation criteria, exact output template & formatting rules
└── scripts/
    └── lookup_templates.py                # stdlib-only Python 3 lookup against Imgflip and Memegen.link
```

Covered by the repository's root MIT `LICENSE` (`license: MIT` in frontmatter).
Non-catalog artifacts from standalone development (editor folders, standalone
`README.md`, and run-specific validation reports containing dates, host names,
and run URLs) stay out of the skill folder and repository.

## Workflow and contracts

```mermaid
flowchart TD
    Q[Request] --> C[Probe active session capabilities: Tiers 1–5]
    C -->|Tier 5 offline| O[State limitation plainly; unverified leads only]
    C -->|Tiers 1–4| M{Classify mode}
    M --> E[Exact retrieval]
    M --> S[Situational discovery]
    M --> T[Template discovery]
    E & S & T --> R1[Round 1: 2–4 diverse queries + optional lookup_templates.py]
    R1 --> R2[Extract canonical name / caption -> Round 2 targeted search]
    R2 --> V{Vision available?}
    V -->|yes| I[Inspect up to 8 deduplicated candidates: text, details, quality, tone]
    V -->|no / fails| U[Record vision unavailable; rely on text metadata]
    I & U --> K[Deduplicate & rank up to 5 matches, Exact / Possible exact / Approximate]
    K --> N{Satisfactory match?}
    N -->|yes| P[Output verified direct image + source URLs verbatim from tool results]
    N -->|no| H[Report empty result + searched sources + 1–2 concrete clues]
```

### Live template helper

`scripts/lookup_templates.py` uses only Python 3's standard library (no
packages, no API keys) to query `https://api.imgflip.com/get_memes` and
`https://api.memegen.link/templates/`, rank locally by substring and token
overlap, deduplicate by normalized name, and emit JSON:

```bash
python3 scripts/lookup_templates.py "two buttons" --limit 8
# On Windows where python3 resolves to the Store alias, invoke with `python`.
```

Output schema:

```json
{
  "query": "two buttons",
  "matches": [
    {
      "name": "Two Buttons",
      "image_url": "https://i.imgflip.com/<id>.jpg",
      "source_url": "https://imgflip.com/memetemplate/<id>/Two-Buttons",
      "provider": "imgflip",
      "score": 18.0
    }
  ],
  "errors": []
}
```

## Invariants

1. **Retrieve only, never generate** — always returns existing memes or blank
   templates; never generates new images, edits pictures, or creates custom
   captioned graphics.
2. **Verbatim URLs only** — every image URL and source URL comes verbatim from
   a tool result in the active run; never reconstructs URL patterns or fabricates
   captions.
3. **Read-only discovery; browser only for bot-check gates** — uses host web
   search, image search, read-only web fetch, vision, and optional
   `scripts/lookup_templates.py`. It does not browse as its search method, so
   browser-cadence and browser-setup rules do not apply and it joins no skill
   group. The one exception is the user-authorized bot-check policy in
   `SKILL.md`: when a controllable browser is present in the session, simple
   human-verification gates are cleared as the user's proxy, and heavyweight
   challenges (image-grid reCAPTCHAs and similar) are rerouted to keyless
   sources rather than solved.
4. **Visual inspection scope and guardrails** — unlike the X profile-scoring
   skills (where text is default and multimodal analysis of an account's posts is
   opt-in), checking candidate meme images is central to meme retrieval when
   vision is available. The skill still enforces:
   - explicit capability check before inspecting images;
   - `unavailable` status reported per entry when vision is absent or fails
     (never silently assuming embedded captions match);
   - a hard read cap of **8** deduplicated candidates per request;
   - no identifying private individuals or inferring personal or sensitive
     traits from people appearing in images (inspect only for captions,
     templates/characters, quality, and visual humour).
5. **Single home per rule** — workflow, safety, cap, and closing checklist live
   in `SKILL.md`; decomposition/tactics/ranking live in
   `references/search-strategy.md`; keyless sources, helper CLI, and Tiers 1–5
   live in `references/sources-and-fallbacks.md`; visual evaluation criteria and
   response formatting live in `references/visual-and-output-guide.md`.
6. **Honest degradation and empty outcomes** — Tier 5 (no search/network tools)
   states the limit plainly and labels any memory-based names *unverified leads*;
   empty searches state what was tried and ask for 1–2 concrete narrowing clues
   rather than padding with weak filler.
7. **Stateless and personal-data-free** — keeps no runtime state file, no user
   accounts, no secrets, and no saved run artifacts inside the skill folder.
   Template names in `references/search-strategy.md` are public meme names, not
   personal data.

## Catalog wiring

README bullet under "The skills"; catalog row in `docs/skills/README.md`; row in
`docs/README.md` Users table and `docs/users/README.md` (table and choose-list);
page at `docs/users/meme-finder.md`; tree entries in
`docs/operators/architecture.md` and [layout](../layout/summary.md); terminology
entry "Meme-finder contract" in [terminology](../terminology.md); summary entry
in [skills summary](summary.md); this file and its [lode-map](../lode-map.md)
row.

Related: [skills summary](summary.md), [skill-verify](skill-verify.md),
[deadpan-reductive-observation](deadpan-reductive-observation.md).
