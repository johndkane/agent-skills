# Visual Evaluation and Output Guide

## 1. Visual Evaluation Criteria

When vision capability is confirmed available and a verified direct image URL or
preview exists (within the per-request candidate cap):

1. **Read embedded text:** Check top/bottom captions, panel labels, and speech
   bubbles to confirm the text matches the user's joke or remembered quote.
2. **Verify visual details:** Confirm character, expression, panel count, and
   framing align with the user's description.
3. **Filter quality and noise:** Reject blurry thumbnails, heavily cropped
   images, broken placeholders, unrelated stock photos, and merch listings (e.g.,
   framed posters, t-shirts, mugs) that merely match keywords.
4. **Evaluate comedic fit:** Confirm the emotional tone matches intent (e.g.,
   dry sarcasm vs. wholesome encouragement).

When vision is unavailable or fails on an image, rely on source titles, page
captions, Know Your Meme descriptions, and Reddit post titles, and note in the
entry that visual inspection was `unavailable` so embedded text was not verified
visually.

## 2. Output Format

Order matches from strongest to weakest (maximum 5). Keep commentary brief so
the memes remain the focus.

```markdown
### 1. <Meme / Template Name> — *(Exact match | Possible exact match | Approximate match)*

![<Short descriptive alt text>](<verified_direct_image_url>)

- **Image:** <verified_direct_image_url>
- **Source:** [<Source Title>](<verified_source_url>)
- **Why it matches:** <1 concise sentence linking the meme to the user's intent.>
- **Note:** *(Optional — include when visual inspection was unavailable, or when there is uncertainty about an exact remembered meme.)*
```

### Formatting Rules

- Omit both `![alt](url)` and the **Image** line when no direct image URL was
  verified — never place a webpage URL inside an image tag.
- Keep **Why it matches** to 1 concise sentence; omit meme history essays unless
  the user asks for origin or background.
- When the user asked for a specific remembered meme and only close candidates
  were found, label them **Possible exact match** or **Approximate match** and
  note what aligns versus what differs.
