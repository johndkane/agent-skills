# Mermaid Reference

Use when a diagram is expressible as structured text without manual positioning.

## Diagram Declarations

Map the standard software diagram type chosen in `SKILL.md` to its portable Mermaid declaration:

| Standard type | Mermaid declaration | Mermaid notes |
| --- | --- | --- |
| Sequence diagram | `sequenceDiagram` | Use explicit `participant`/`actor` aliases and return arrows (`-->>`) for responses |
| State machine diagram | `stateDiagram-v2` | Always use `-v2` rather than legacy `stateDiagram`; include `[*]` start/end states |
| Entity-relationship diagram (ERD) | `erDiagram` | Express cardinality with crow's-foot notation (`\|\|--o{`, `\|\|--\|{`) |
| Class diagram | `classDiagram` | Reserve for static type/module structure; never use it for runtime service architecture |
| Architecture / C4-style component | `flowchart` | Use explicit boundary subgraphs; use Mermaid `C4Context`/`C4Container` only when the target renderer is confirmed to support experimental C4 syntax |
| Deployment diagram | `flowchart` | Model hosts, clusters, and environments as nested boundary subgraphs containing deployed units |
| Network & infrastructure topology | `flowchart` | Nest VPC/VNet, subnet, and AZ/region subgraphs; label protocol/port and sync vs. async failover paths; switch to draw.io if nesting becomes crowded |
| Data flow & threat-model (DFD) | `flowchart` | Use cylinders `[(Store)]` for data stores, dashed subgraphs for trust boundaries, and data-payload labels on edges |
| Event / messaging topology | `flowchart` | Visually distinguish brokers/topics/queues from services; label event names on edges and show retry/DLQ paths explicitly |
| CI/CD & release pipeline | `flowchart LR` | Run left-to-right across stage/environment subgraphs; mark manual approval gates and rollback paths clearly |
| Observability & telemetry pipeline | `flowchart LR` | Separate signal paths (logs, metrics, traces) from instrumentation through collectors to stores, dashboards, and alerts |
| Flowchart / activity diagram | `flowchart` | Keep one dominant flow direction (`TD` or `LR`); use subgraphs only when actor/stage swimlanes stay legible |
| Dependency / hierarchy graph | `flowchart` | Use consistent single-direction dependency or inheritance arrows; call out cycles explicitly |
| Git / schedule / timeline / UX | `gitGraph`, `gantt`, `timeline`, `journey`, `pie`, `mindmap` | Use only when the request directly calls for that specialized view |

## Practical Patterns

### Flowchart

```mermaid
flowchart TD
    client[Client] --> api[API]
    api --> db[(Database)]
    api --> queue[Queue]
```

### Sequence Diagram

```mermaid
sequenceDiagram
    participant U as User
    participant W as Web App
    participant A as API
    U->>W: Submit form
    W->>A: POST /orders
    A-->>W: 201 Created
    W-->>U: Confirmation
```

### ER Diagram

```mermaid
erDiagram
    USER ||--o{ ORDER : places
    ORDER ||--|{ ORDER_ITEM : contains
```

## Editing Rules

- Single top-level diagram declaration per fenced block or `.mmd` file unless the user wants multiple.
- Short, stable node IDs and concise, human-readable, parser-safe labels; avoid inline paragraphs.
- Multi-line labels wrap at a narrow render width and fuse into run-on text — structure them per `## Multi-Line Node Labels` below.
- Subgraphs only when they materially clarify grouping.
- Edges connect concrete nodes, not subgraph IDs; prefer nearby concrete or anchor nodes over distant container-like targets.
- No over-styling with classes unless styling carries meaning.
- Preserve existing node IDs unless actively harmful; verify every referenced node ID is declared once and edges still land on the intended node after renames/refactors.
- Unsupported syntax → pick a simpler construct.
- All Mermaid text, connectors, and container borders contrast with their rendered surface across both light and dark themes: node labels, section labels, notes, connector labels, and arrows crossing subgraphs. Never style subgraphs with opaque pastel fills that hide dark-mode grey arrows.
- Label text is part of syntax validation: plain language, no embedded double quotes, escaped quotes, or dense punctuation.
- No literal `\n` as a portable line break; use `<br/>` where supported, otherwise shorten or split wording.
- Connector labels stay visually plain and background-transparent; no draw.io-style backfills, filled label plates, or semi-opaque boxes.
- `mmdc` installed → default validation path; require a successful render before the edit is complete.
- Preview when possible; visually detached or ambiguous edges are correctness bugs.
- Long edge misses target → re-layout nodes, add an intermediate anchor node, or split the diagram.

## Local CLI Validation

- Check `mmdc` first.
- Probe cross-platform: `PATH` → package-manager shims → OS app install locations.
- Windows fallbacks: `%AppData%\npm`, Scoop shims, Chocolatey `bin`, explicit install folders.
- macOS fallbacks: `/opt/homebrew/bin`, `/usr/local/bin`, `~/Applications`, `/Applications`.
- Linux fallbacks: `~/.local/bin`, `/usr/local/bin`, `/usr/bin`, `/snap/bin`, AppImage paths.
- Standalone `.mmd` → render directly.
- Mermaid in Markdown → extract the fenced block to a temp `.mmd`, render that.
- `mmdc` not installed → `npx -y @mermaid-js/mermaid-cli -i in.mmd -o out.png -p puppeteer.json -s 2 -b white`, with a puppeteer config `{"executablePath":"<path/to/chromium-browser>"}` pointing at a locally installed Chromium-based browser (use forward slashes on Windows — JSON backslash escapes fail). When a diagram uses custom node/subgraph styling, also render under dark mode (`-t dark -b "#0d1117"`) to verify arrows, borders, and titles stay legible on GitHub dark theme. Inspect the rendered PNG visually; if rendering is still unavailable, fall back to a Mermaid-compatible preview or manual structural validation and note that CLI rendering was unavailable. Never skip validation.

## Label Safety

- Prefer `Add apple`, `Cache hit`, `POST /orders` over embedded source-code examples.
- Exact code/string literals like `Add("apple")` belong in surrounding Markdown, not inside a label.
- Need a visual line break → `<br/>` if the family supports it; else shorten to a single-line phrase and move detail to prose.
- No escaped quotes (`\"apple\"`) in labels; some renderers reject them even when structure is valid.
- No literal `\n` in labels unless syntax explicitly interprets it and preview confirms.
- Parser error near a label → simplify the label first and re-check before broader changes.

### Safer Example

Instead of (intentionally invalid syntax — fenced as `text` so viewers don't try to render it):

```text
flowchart TD
    list -->|"Add(\"apple\"), Add(\"banana\")"| state
```

Prefer:

```mermaid
flowchart TD
    list -->|"Add apple, Add banana"| state
```

Describe exact method calls in prose if precision matters.

## Subgraph Titles

Mermaid draws a subgraph title straddling the container's top border — exactly where edges entering the cluster are routed — so titles read struck-through, worst on short containers. Reproduced in stock `mermaid-cli`; not a viewer quirk.

- Renderer-proof fix: make the title a node inside the container, wired into the flow (`title1 --> validate`), and blank the container label: `subgraph stage1[" "]`. Edges stop at node borders and never cross the text. Bare empty brackets `subgraph id[]` are a parse error — a quoted single space is the blank form.
- Keeping a real title: pad it below the border with a leading break — `subgraph worker["<br/>Worker"]`.
- No invisible links (`~~~`) for positioning: the syntax postdates Mermaid 10.3 and older renderers fail the whole diagram. Real edges order title nodes naturally.

## Disconnected Pieces

A node or subgraph with no edges is a separate layout component: the renderer packs it wherever it likes and grows the canvas to fit — a legend band pushes the whole diagram sideways or floats mid-flow. Keep legends, notes, and decoration out of the diagram entirely (text in the host document beneath the diagram); a flowchart draws only the flow.

## Multi-Line Node Labels

Flowchart nodes with HTML labels auto-wrap at a narrow default width (~200px in stock `mermaid-cli`, roughly 20–25 characters per line). Each `<br/>`-separated clause wraps independently, and long clauses fuse into one undifferentiated run-on block, often splitting hyphenated terms mid-word. The defect is invisible in source; only the render shows it.

- Keep every logical line short — ~25 characters or fewer — so items stay compact and don't wrap into each other.
- Quote the label and build hierarchy explicitly: `<b>` on the heading and key terms, `<br/><br/>` between heading and body, then numbered or bulleted `action → outcome` lines.
- More than a heading plus 2–3 short items → split into separate nodes or move the detail to surrounding prose (see [references/styling.md](styling.md) Labeling).
- Still fuses into prose in the render → shorten the copy or split the node.
- HTML labels are the default in `mermaid-cli` and most viewers; where a renderer has them off, use single-line labels instead.

Valid source, unreadable render (fenced as `text` so viewers don't render it):

```text
flowchart TD
    step[Follow-up actions finish the job<br/>notify the requester once approved<br/>archive the record when everything completes]
```

Prefer (quoted label, explicit hierarchy, short numbered lines):

```mermaid
flowchart TD
    step["<b>Follow-up actions</b><br/><br/>1. <b>notify</b> → requester told<br/>2. <b>archive</b> → record closed"]
```

## Theme-Safe Containers

GitHub and dark-mode viewers render Mermaid arrows and edge-label plates in light grey suited to a dark page canvas. Styling a `subgraph` with an opaque near-white pastel fill (`fill:#e8f5e9`, `fill:#ffebee`, `fill:#e3f2fd`) makes dark-mode arrows nearly invisible inside the frame and creates jarring light boxes on dark pages.

- Default to transparent grouping frames (`fill:none`) with a mid-tone semantic border (`stroke-width:2px`, dashed or solid) that contrasts with both `#ffffff` and `#0d1117` (e.g., `#43a047` green, `#1e88e5` blue, `#e53935` red, `#fb8c00` orange, `#8e24aa` purple).
- Omit `color:` on transparent subgraph `style` lines so Mermaid's active theme chooses dark title text in light mode and light title text in dark mode automatically.
- For nested containers where depth shading helps, use a low-opacity wash (`fill:#2e7d32,fill-opacity:0.10`) and still omit `color:` — never an opaque pastel hex.
- Update the diagram legend to describe frames by their outline (e.g., `red-outlined frame`) rather than a light fill.

```mermaid
flowchart LR
    classDef coreNode fill:#1b5e20,stroke:#0c3d10,color:#ffffff
    subgraph core[Shared core]
        api[API] --> svc[Service]
    end
    style core fill:none,stroke:#43a047,stroke-width:2px,stroke-dasharray:5 3
    class api,svc coreNode
```
