# software-diagrams

The catalog's software-diagram skill: it creates and updates architecture,
service, flow, sequence, ERD, deployment, state, integration, and dependency
diagrams in Mermaid (`.mmd` or Markdown fenced blocks) or uncompressed draw.io
XML (`.drawio`). Canonical instructions:
[`SKILL.md`](../../.agents/skills/software-diagrams/SKILL.md); human page:
[`docs/users/software-diagrams.md`](../../docs/users/software-diagrams.md).
Project-agnostic and applicable to any software solution.

## Skill folder shape

```text
.agents/skills/software-diagrams/
├── SKILL.md                           # workflow, type snapping, format priority, routing, cross-format validation, checklist
└── references/
    ├── mermaid.md                     # Mermaid declaration map, label safety, multi-line labels, subgraph titles, theme-safe containers, disconnected pieces, mmdc/npx CLI
    ├── drawio.md                      # raw XML schema, encoded decoding, page bg, label vertices, XML checklist, CLI
    └── styling.md                     # palette, contrast, connectors vs containers, layout, below-diagram legends
```

Covered by the repository's root MIT `LICENSE` (declared as `license: MIT` in
frontmatter), matching the rest of the catalog. Non-catalog wrapper files
(`.agents/`, `skills-lock.json`, `AGENTS.md`, `CLAUDE.md`, `.github/`,
`.gitignore`, `README.md`, `agents/openai.yaml`) and redundant starter templates
(`assets/`) are not carried: catalog skills hold `SKILL.md` plus optional
`references/`, `scripts/`, and `assets/` only when they add real value, while
human overview docs live on the `docs/users/` page.

## Rules the skill carries

- **Snap to standard diagram type** — matches the question to its standard
  software or infrastructure diagram type by default (sequence/auth handshake,
  state machine, ERD, class, C4/component architecture & bounded contexts,
  deployment, network & infrastructure/HA/DR topology, data flow & threat model
  DFD, event/messaging topology, CI/CD release pipeline, observability &
  telemetry pipeline, flowchart/activity/runbook, dependency/RBAC hierarchy, or
  specialized git/timeline/gantt/journey) rather than falling back to a generic
  flowchart; honors explicit user overrides and keeps one view and abstraction
  level per diagram. Format-specific declaration/notation mappings live in
  `references/mermaid.md` and `references/drawio.md`.
- **Format priority & no silent migration** — user-named format → existing file
  format → Mermaid in Markdown for docs → draw.io for exact placement,
  swimlanes, or mixed canvas layouts → default Mermaid. Migration is
  user-requested only.
- **Grounded in actual implementation** — inspect local code, docs, existing
  diagrams, and any connected external/MCP sources; never invent dependencies;
  keep terminology aligned and readable for newcomers.
- **Small, diff-friendly edits** — UTF-8 no BOM; preserve IDs, labels, layout
  intent, and surrounding prose; decode compressed `.drawio` files to raw XML
  before structural edits (`references/drawio.md`).
- **Theme-safe styling & below-diagram legends** (`references/styling.md`) —
  high-contrast fills or the host repo's palette; distinct container outlines vs
  connector lines; weak contrast is a correctness failure. Grouping frames split
  by canvas: theme-adaptive Mermaid canvases get transparent frames with
  mid-tone borders (low-opacity washes only for nested depth, never opaque
  pastels), fixed-background draw.io keeps semantic tints with darker outlines.
  Every diagram whose colors or shapes carry meaning gets a plain-text `Legend:`
  directly beneath the diagram (never inside it) using portable glyphs covering
  every rendered variant, including unstyled defaults, with frames described by
  outline rather than fill.
- **Mermaid safety** (`references/mermaid.md`) — single top-level declaration,
  edges to concrete nodes (not subgraph IDs), parser-safe plain labels,
  bg-transparent connector labels, multi-line labels kept to short lines with
  explicit `<b>`/`<br/><br/>` hierarchy so narrow auto-wrap cannot fuse them
  into run-on text, theme-safe containers (`fill:none` frames with mid-tone
  strokes, `color:` omitted so titles adapt, opaque pastel fills banned),
  subgraph-title collision fixes
  (`subgraph id[" "]` + internal title node or `<br/>` padding; no `~~~`), and
  no disconnected clusters.
- **draw.io raw XML** (`references/drawio.md`) — `compressed="false"`, explicit
  page background, strict `<diagram>`/`<root>`/`<mxCell>` schema, explicit
  `source`/`target` IDs, `Background Style = None` / `labelBackgroundColor=none;`
  for transparent non-connector text, and dedicated semi-opaque label vertices
  (`fillOpacity=70`) for edge and branch labels.
- **Render verification** — syntax checks are insufficient: title/border
  overlaps, edges through labels, wrapped label text collapsing into run-on
  blocks, dark-mode arrow/container contrast loss, and layout blowouts appear
  only in the render; inspect rendered output (styled diagrams also under
  `-t dark -b "#0d1117"`) using local `mmdc` (or `npx -y @mermaid-js/mermaid-cli` with a
  puppeteer config pointing at a local Chromium-based browser using forward
  slashes) or local `drawio` CLI before completing, falling back to
  preview/manual review with a note only when CLI tools are unavailable.

```mermaid
flowchart TD
    R[Request: create or update diagram] --> I[Inspect code, docs, existing files, external sources]
    I --> T[Snap to standard software diagram type unless overridden]
    T --> F{Format choice}
    F -->|Mermaid| M[Read references/mermaid.md + styling.md]
    F -->|draw.io| D[Read references/drawio.md + styling.md]
    M --> W[Write UTF-8 artifact + below-diagram legend]
    D --> W
    W --> V[Render with mmdc/npx or drawio CLI, else preview/manual]
    V --> P{Attached arrows, contrast, legend, XML/syntax OK?}
    P -->|no| W
    P -->|yes| U[Update nearest README/index if added or renamed]
```

## Identity

- Not a group member: no browser account, no group-shared file, no runtime
  state; `compatibility` declares file read/write access and optional shell
  access for local CLI render validation.
- Self-contained: every relative link in `SKILL.md` resolves one level deep
  inside the folder (`references/mermaid.md`, `references/drawio.md`,
  `references/styling.md`). The `docs/diagrams/` string in `SKILL.md` names a
  target repository's diagram directory, not a link into this repository (same
  judgment as [software-documentation](software-documentation.md)'s `docs/`
  strings).
- Rules live once: format-specific and styling/legend rules stay in their
  owning `references/*.md` files rather than being duplicated in `SKILL.md`.
- Project-agnostic and free of personal data or run artifacts: examples use
  generic software components (`Client`, `API`, `Database`, `Worker`),
  `@mermaid-js/mermaid-cli` is an npm package name, and CLI discovery lists
  standard OS install directories with a `<path/to/chromium-browser>`
  placeholder.

## Catalog wiring

README bullet under "The skills"; catalog row in `docs/skills/README.md`; row in
`docs/README.md` users table and `docs/users/README.md` (table and choose-list);
page at `docs/users/software-diagrams.md`; tree entries in
`docs/operators/architecture.md` and [layout](../layout/summary.md); the
terminology entry "Software-diagram contract"; this file and its `lode-map.md`
row.

Related: [skills summary](summary.md), [skill-verify](skill-verify.md),
[software-documentation](software-documentation.md).
