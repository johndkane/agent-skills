# Diagram Styling Reference

Use when the repository provides no stronger diagram convention.

## Goals

- Max readability in rendered diagrams + raw source review.
- Semantic meaning preserved through consistent color use.
- Diagrams maintainable by humans + agents.
- Containment/flow visually distinct at a glance — especially in dense technical diagrams.

## Default Palette Strategy

Reuse the host repository's established semantic palette when one exists, and state it in the legend even when it seems obvious. Otherwise use dark high-contrast node fills with white text across a small set of semantic color families used consistently:

- green — user-owned logic, app code, product-specific components
- blue — framework, platform, infra components
- orange — adapters, boundaries, config-oriented pieces
- red — third-party plugins, external integrations, warnings, security-sensitive elements
- purple — runtime services, cross-cutting concerns
- blue-grey/slate — neutral labels, legends, non-primary supporting elements

Containers/grouping frames:
- On theme-adaptive canvases (Mermaid on GitHub, VS Code, Obsidian), default to transparent frames (`fill:none`) with a mid-tone semantic border (`2px`, dashed or solid) and theme-default title text (no hardcoded `color:`) so arrows, edge-label plates, and titles keep native contrast on both light and dark pages.
- Use a low-opacity semantic wash (`fill-opacity:0.08–0.12`, still without hardcoded `color:`) only when nested containers need depth separation; never use opaque near-white pastel fills (`#e8f5e9`, `#ffebee`, `#e3f2fd`) in Mermaid, which wash out dark-mode grey connectors.
- On explicit fixed-background canvases (draw.io with an opaque page fill), lighter semantic tints with darker outlines remain safe.
Never style containers and connectors as the same kind of line. Grouping boundaries = structural framing, not another arrow.
Treat as priority, not optional polish.

## Labeling

- Clear diagram title.
- Short subtitle, caption, or nearby context sentence explaining scope.
- Bold labels for major nodes/groups.
- Regular text for small annotations, examples, code-like snippets.
- Multi-part node bodies get explicit hierarchy: bold heading, a visual gap before the body, then numbered or bulleted `action → outcome` items — never stacked unpunctuated prose lines. Keep lines short so auto-wrapping never merges distinct items.
- A node needing more than a heading plus 2–3 short items to stay legible → split it into separate nodes or move the detail to surrounding prose.
- All text visibly contrasts with the immediate surface behind it.
- No white/near-white text on light fills, light page areas, or light local label treatments.
- No dark/near-dark text on dark fills, dark page areas, or dark local label treatments.
- Text on mixed/busy/ambiguous surface → change text color or local treatment until distinctly readable.
- Weak text contrast = correctness failure, not optional polish.

## Connectors

- Visible arrowheads, at least medium-weight strokes.
- Solid connectors — normal required interactions.
- Dashed connectors/borders — optional, replaceable, or extensible parts.
- Connector color/stroke treatment distinct from container/section outlines.
- Dense diagrams: darker/more directional arrow styling, quieter container borders so flows stay legible.
- Dense diagram looks like a field of similar lines → simplify structure or split diagram.
- No separate connectors riding the same visual path for long stretches.

## Layout

- Compact enough for common doc widths.
- One dominant flow direction.
- Enough whitespace that later edits don't force immediate re-layout.
- Offset, reroute, or shorten lines that would otherwise overlap or stack.

## Legend Coverage

- Any diagram whose colors or shapes carry meaning gets a legend covering every rendered variant — including default-styled nodes, which renderers draw as theme greys (dark grey on dark themes, pale grey on light). Audit the render, not the source: unmapped defaults are the most common legend gap.
- Style every meaningful node with an explicit class so its color is deterministic across light and dark themes; reserve default styling for actors genuinely outside the system (an end user, a caller, an external service) and give that default its own legend point.
- The legend is text in the host document directly beneath the diagram — never inside it. An in-diagram legend is a laid-out cluster: it competes for canvas space, inflates the drawing, and lands wherever the renderer decides.
- Format: bold `Legend:` lead, one bullet per color or shape — portable color glyph first (🟩🟦🟥🟪⬛⬜🟧, 🛢️ for cylinders), bold color or shape name, then its meaning. Glyphs survive every renderer and theme; HTML coloring does not.
- A uniformly default-styled diagram needs no legend — one would only restate what the reader sees.
