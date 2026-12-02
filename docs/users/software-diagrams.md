# software-diagrams

The software and infrastructure diagram skill for any codebase. It creates and
updates application, architecture, data, security, messaging, CI/CD,
observability, deployment, and network/infrastructure diagrams in Mermaid
(`.mmd` or Markdown code blocks) or uncompressed draw.io XML (`.drawio`) so
every diagram stays editable, diffable, and easy to review alongside your code.

Install by copying the `software-diagrams` folder into the skills directory your
host reads — `SKILL.md` and `references/` travel together as the skill. This
page explains it and is not part of the install.

## When it triggers

- "draw an architecture / service / deployment diagram for this project"
- "add a Mermaid sequence or flowchart diagram to these docs"
- "update this `.drawio` or `.mmd` diagram to match the current code"
- "replace this ASCII diagram or prose description with an editable diagram"

It sticks to Mermaid and draw.io. It is not for PlantUML, Excalidraw, Visio, or
raster image generation unless you explicitly ask for another format.

## What it does

| Rule | What it enforces |
| --- | --- |
| Grounded in real code | Reads your code, docs, existing diagrams, and any connected external sources before drawing — real modules, services, tables, queues, and endpoints, never invented dependencies. |
| Snaps to the standard diagram type | Picks the standard diagram type that fits your question — sequence (including auth/OIDC handshakes), state machine, ERD, class, C4/component architecture (including bounded contexts), deployment, network & infrastructure topology (VPCs, subnets, HA/DR failover), data flow & threat-model (DFD), event/messaging topology, CI/CD pipeline, observability pipeline, flowchart/activity (including runbooks and swimlanes), or dependency/RBAC hierarchy — instead of dumping everything into a generic flowchart, unless you ask for a different type. |
| Picks the lightest editable format | Honors the format you ask for, keeps an existing file's format on edits, embeds Mermaid in Markdown for docs, and uses draw.io when exact placement, swimlanes, dense nested network/cloud topologies, or canvas composition matter. Never migrates formats silently. |
| Small, diff-friendly edits | Keeps existing labels, IDs, layout intent, and surrounding prose intact when updating a diagram, and writes UTF-8 with no BOM. Compressed `.drawio` files are decoded to raw XML before structural edits. |
| Theme-safe styling and contrast | Uses high-contrast dark fills with white text (or your repo's existing palette), keeps container outlines visually distinct from arrows, treats weak text contrast as a correctness bug, and keeps Mermaid grouping frames transparent with mid-tone borders so light and dark modes both keep native contrast (fixed-background draw.io keeps semantic tints). |
| Below-diagram legends | Whenever colors or shapes carry meaning, places a plain-text `Legend:` directly beneath the diagram with portable color glyphs covering every rendered variant — including unstyled default nodes — never inside the graph. |
| Renderer-safe Mermaid | Uses concise, parser-safe labels, keeps multi-line node text short and structured so narrow wrapping can't fuse it into a run-on block, avoids subgraph title/border collisions and disconnected clusters, and keeps connector labels background-transparent. |
| Strict raw draw.io XML | Writes uncompressed `compressed="false"` XML with explicit page backgrounds, explicit `source`/`target` connector IDs, and dedicated semi-opaque label vertices (`fillOpacity=70`) for edge and branch labels so dark and light editors render cleanly. |
| Render-checked before finishing | Syntax alone isn't enough — inspects rendered output using local `mmdc` (or `npx` with a local Chromium-based browser) or `drawio` CLI when available, adds a dark-mode render for styled diagrams so theme-adaptive contrast loss can't hide, and notes when it falls back to preview or manual inspection. |
| Written for newcomers | Keeps titles plain and spells meaning into labels instead of leaning on project jargon a new reader can't decode; updates the nearest `README.md` or diagram index when adding or renaming standalone diagrams. |

## Requirements

| Need | Why |
| --- | --- |
| File read and write access | Reads your codebase and existing docs, and writes `.md`, `.mmd`, or `.drawio` files |
| Shell access (optional) | Runs local `mmdc`, `npx`, or `drawio` CLI rendering to verify the visual output; falls back to preview or manual review if unavailable |

No browser account or network login is required. When local `mmdc` is not
installed, optional `npx` rendering uses `@mermaid-js/mermaid-cli` with a
locally installed Chromium-based browser.

## Safety

- It edits diagram files and their surrounding docs/index entries, never
  application code.
- It never silently migrates a diagram from Mermaid to draw.io (or back) during
  an unrelated edit, and never guesses edits inside a compressed `.drawio`
  payload it cannot decode.
- Required visual and XML checks — attached arrowheads, readable contrast,
  valid raw XML — are not traded away for speed; a failing check means the
  diagram is fixed before finishing.

## Related

- [User guide](README.md) — choose a skill and what it needs
- [Getting skills](getting-skills.md) — ask your agent or copy a folder
- [Invoking skills](invoking.md) — how to call it in your host
- [Skills reference](../skills/README.md) — the catalog rules behind every skill
