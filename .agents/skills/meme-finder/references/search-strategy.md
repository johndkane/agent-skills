# Search Strategy, Modes, and Ranking

## 1. Decompose the Request

Before running any search, break the prompt into four dimensions:

| Dimension | Questions to answer |
| --- | --- |
| **Literal cues** | Quoted text, character names, objects, colors, panel count, art style (photo, comic, anime, screenshot, stock photo). |
| **Misremembered cues** | Could the user be paraphrasing a famous caption? (e.g., *"guy sweating over two red buttons"* → **Daily Struggle / Two Buttons**; *"this is okay dog in burning room"* → **This Is Fine**). |
| **Subtext & tone** | Deadpan, self-deprecating, sarcastic, passive-aggressive, existential dread, smug, or celebratory? |
| **Domain / culture** | Software dev, corporate/office, gaming, anime, politics, relationships, niche fandom? |

## 2. Mode-Specific Tactics

### Exact Retrieval

- **Round 1 (Identify canonical name):** Query Know Your Meme and web search
  with visual descriptors + `"meme"` or paraphrased caption + `"meme"`.
- **Round 2 (Verify & fetch):** Search specifically for the discovered canonical
  name or origin to get the cleanest image URL and authoritative source.
- **Ordering:** Put the highest-confidence exact candidate first. When 2–3
  candidates remain plausible, label each **Possible exact match** and state the
  distinguishing detail.

### Situational Discovery

- **Round 1 (Map situation → meme archetypes):** Translate the situation into
  2–3 comedic angles (e.g., *"deploying on Friday"* → reckless confidence,
  impending disaster, pretending everything is fine). Search relevant Reddit
  communities (`site:reddit.com/r/ProgrammerHumor`, etc.) and image search for
  existing captioned memes.
- **Round 2 (Expand formats):** Pair high-fit templates with the topic (e.g.,
  `"This Is Fine" production deploy meme`, `"Chuckles I'm in danger" Friday
  deploy meme`).
- **Ordering:** Prioritize comedic punch, format variety (do not return 5 copies
  of one template), and immediate shareability.

### Template Discovery

- **Round 1 (Structural match):** Map the logical structure of the idea:
  - *A vs. B preference* → Drake Hotline Bling, Distracted Boyfriend, Winnie the Pooh
  - *Escalating realization / irony* → Expanding Brain, Clown Applying Makeup, Gru's Plan
  - *Forced choice / dilemma* → Two Buttons, Sweating Jordan Peele
  - *Denial / chaos* → This Is Fine, Woman Yelling at a Cat, Disaster Girl
  - *Unexpected consequence* → Surprised Pikachu, Stick in Bike Wheel (Bike Fall), Anakin/Padme ("For the Better, Right?")
- **Round 2 (Verify live templates):** Run `scripts/lookup_templates.py "<query>"`
  when Python 3 and outbound HTTPS are available, or search Imgflip and Know
  Your Meme for verified blank template URLs and origin links.
- **Ordering:** Prioritize instant recognizability and clean structural fit.

## 3. Iterative Refinement Loop

1. **Broad probe:** Run 2–4 diverse queries (visual + paraphrased caption +
   community/domain).
2. **Signal extraction:** Note canonical meme names, template names,
   character/show origins, or recurring phrases in Round 1 results.
3. **Targeted follow-up:** Run 1–2 refined queries using the discovered
   canonical name or exact caption to retrieve direct image URLs and
   authoritative sources.
4. **Pivot on dead ends:** If results are noisy or off-target, drop overly
   specific words, switch from caption search to visual description (or vice
   versa), or target a specific subreddit or Know Your Meme.

## 4. Deduplication and Ranking

- **Deduplicate** by:
  - Same underlying image URL or CDN mirror (e.g., `i.imgflip.com` vs. a
    re-upload).
  - Near-identical caption variations of the exact same joke.
  - Watermarked, cropped, or merch/poster reposts when a cleaner original
    exists.
- **Rank** in priority order:
  1. Fidelity to the user's actual intent and tone.
  2. Comedic or contextual appropriateness (whether the joke actually lands).
  3. Image clarity and source reliability (prefer direct images from Imgflip,
     Know Your Meme, Reddit `i.redd.it`, or Memegen over hotlink-blocked blogs).
  4. Format diversity (for situational and template discovery).
