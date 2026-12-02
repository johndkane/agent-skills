---
name: software-diagrams
description: >-
  Create or update source-controlled software and infrastructure diagrams in
  Mermaid (.mmd or Markdown fences) or draw.io (.drawio). Automatically snaps to
  the standard diagram type for each case (sequence, state, ERD, class,
  C4/component architecture, deployment, network/infrastructure topology,
  DFD/threat model, event/messaging topology, CI/CD pipeline, observability
  pipeline, flowchart/activity, dependency/hierarchy graph) unless another type
  is requested, keeping outputs editable, diffable, and human-reviewable. Not
  for PlantUML, Excalidraw, Visio, SVG/PNG image generation, or raster exports
  unless the user explicitly overrides.
license: MIT
compatibility: >-
  Requires file read/write access; optional shell access for local mmdc, npx,
  or draw.io CLI render validation.
---

# Software Diagrams

Text-first diagrams. Mermaid = concise, source-controlled. draw.io = layout, position, mixed visual.

## Scope

Create or edit:
- Mermaid `.mmd` files or Markdown fenced blocks
- draw.io `.drawio` XML

For: application, architecture, data, security, messaging, CI/CD, observability, deployment, and network/infrastructure diagrams.

No PlantUML, Excalidraw, SVG, PNG, Visio, or image generation unless the user overrides.

## Workflow

1. Inspect the request, code, docs, and existing diagrams → snap to the standard software diagram type for the question, then pick format and abstraction level.
2. Base the diagram on actual implementation — real modules, services, tables, queues, endpoints, and boundaries.
3. Inspect the local workspace first; when connected external tools or MCP servers are available (for remote repositories, issue trackers, or external APIs/schemas), use them to verify facts rather than guessing. Never invent dependencies.
4. When editing, reuse the existing format unless the user asks to migrate.
5. When type or notation is unclear, research the convention before inventing structure.
6. When no format is specified, pick the simplest editable format that preserves intent.
7. Output diagram source directly — never describe-only unless concepts-only was requested.
8. Validate rendered structure, not just text syntax; if a required rule fails, the diagram is incomplete.
9. Keep output diff-friendly.

## Non-Negotiable Rules

- Required rules are mandatory, not preferences.
- Any format rule failing in preview, render, or source review leaves the diagram incomplete.
- Never trade correctness, readability, or theme-safe rendering for speed or layout shortcuts.
- Format-specific rules override general preferences on conflict.

## Diagram Type Selection

Snap automatically to the standard software diagram type that fits the question unless the user explicitly requests a different type or an existing diagram is being updated in place. Never fall back to a generic boxes-and-arrows flowchart when a specialized standard type fits.

| Question / subject | Snap to standard type | Minimum scope when underspecified |
| --- | --- | --- |
| Time-ordered interactions, request/response, auth/OAuth/OIDC handshakes, callbacks | **Sequence diagram** | Main actors/participants, ordered messages, key responses and failure paths |
| Status transitions, lifecycle rules, events, guards | **State machine diagram** | Valid states, initial/terminal states, triggering events and transitions |
| Tables, schemas, domain entities, keys, cardinality | **Entity-relationship diagram (ERD)** | Core entities, key identifiers, cardinality relationships |
| Classes, interfaces, inheritance, static type/module structure | **Class diagram** | Primary types, key contracts/methods, structural relationships |
| System context, containers, services, components, DDD bounded contexts | **Architecture / C4-style component diagram** | Main runtime components, trust/system boundaries, external actors, directional edges |
| Hosts, clusters, environments, where software artifacts run | **Deployment diagram** | Runtime nodes/environments, boundaries, deployed units, key runtime dependencies |
| VPCs/VNets, subnets, DNS, load balancers, firewalls, multi-AZ/region HA & DR failover | **Network & infrastructure topology** | Network/zone boundaries, ingress/egress routing, protocols/ports, failover and replication paths |
| Data movement, PII/secrets handling, encryption, STRIDE / security review | **Data flow & threat-model diagram (DFD)** | External actors, processes, data stores, data-labeled flows, dashed trust boundaries |
| Async producers, topics, queues, streams, consumer groups, retries, DLQs | **Event / messaging topology** | Producers, brokers/topics/queues with event names, consumer groups, retry and dead-letter paths |
| Source, build, test, security scans, artifacts, IaC, promotion gates, rollback | **CI/CD & release pipeline** | Left-to-right stages, parallel checks, artifact handoffs, approval/promotion gates, rollback path |
| Instrumentation, collectors/agents, logs/metrics/traces stores, dashboards, alerts | **Observability & telemetry pipeline** | Sources, collectors, signal backends (logs/metrics/traces), dashboards and alerting/escalation targets |
| Process steps, branching logic, runbooks/triage trees, cross-actor workflows | **Flowchart / activity diagram** (swimlanes when actor handoffs matter) | Entry/exit, major steps, decisions, branches, and escalation/termination outcomes |
| Package, module, service dependencies, or IAM/RBAC/policy inheritance | **Dependency / hierarchy graph** | Nodes and directed dependency/inheritance edges (flag cycles if present) |
| Branching/release history, schedules, milestones, UX steps | **Git graph / Gantt / Timeline / User journey** | Branches, phases, events, or user stages relevant to the question |

- **Honor explicit overrides**: if the user names a specific diagram type, use it.
- **One view per diagram**: keep one semantic view and one abstraction level per diagram. If a request spans two distinct views (such as static architecture and runtime message order), draw the primary view for the question or split into two standard diagrams.
- Use real code names over placeholders; show system boundaries when crossing services or trust zones and distinguish internal from external.

## Format Selection

Priority:
1. User-named format.
2. Preserve existing file format.
3. Mermaid in Markdown when the output belongs in docs.
4. draw.io when exact placement, swimlanes, dense nested network/cloud topologies, or canvas composition matter.
5. Default: Mermaid — lighter to diff and edit.

**Migration**: User-requested only. Preserve labels, grouping, edge meaning, and terminology. Never silently migrate during unrelated edits.

## Editing Existing Diagrams

- Read the file first; preserve format.
- Make the smallest coherent change that satisfies the request.
- Preserve labels, IDs, layout intent, and surrounding document structure.
- No revamp unless requested or the diagram violates correctness/readability.
- Save files as UTF-8 with no BOM.
- Mermaid in Markdown: edit only the targeted fenced block unless surrounding prose also needs updating.
- Encoded/compressed `.drawio`: follow the decode workflow in [references/drawio.md](references/drawio.md) before making structural edits.

## Mermaid

Read [references/mermaid.md](references/mermaid.md) before writing or editing Mermaid diagrams — it owns Mermaid declaration syntax per standard diagram type, editing rules, parser-safe labels, multi-line label structure, subgraph title rendering, theme-safe containers, disconnected pieces, and `mmdc`/`npx` CLI validation.

## Draw.io

Read [references/drawio.md](references/drawio.md) before writing or editing `.drawio` files — it owns raw-XML requirements, encoded-file decoding, shape/connector patterns, explicit page backgrounds, semi-opaque label vertices, the XML safety checklist, and `drawio` CLI validation.

## Styling and Legends

Read [references/styling.md](references/styling.md) when applying color, contrast, connector/container differentiation, layout, or legends (which live as text directly beneath the diagram and cover every rendered color/shape variant including defaults).

## Output Conventions

- Mermaid: embed in `.md` when developers read it alongside technical explanation; use standalone `.mmd` when reused, large, or already `.mmd`.
- Mermaid in Markdown: wrap in a ` ```mermaid ` fenced block, self-contained so it reads cleanly when previewed alone, with a short heading and 1–2 lines of scope/interpretation above, one primary diagram per section, and a small TOC if a page holds multiple diagrams.
- draw.io: `.drawio` extension.
- Replacing ASCII or prose descriptions: preserve original meaning.
- Create or edit a document artifact — never leave the result in chat only.
- Update the nearest `README.md` or diagram index when adding, renaming, or linking standalone diagrams.
- Place in established directories (`diagrams/`, `docs/diagrams/`) or alongside supporting docs; preserve existing placement.
- Use descriptive filenames (`auth-sequence.mmd`, `deployment.drawio`), never generic names (`diagram1.drawio`).
- Repo docs must not depend on external viewer links unless the user requests them.

## Validation

Structural checks prove syntax; only a render proves readability. Title/border overlaps, edges through labels, wrapped node text collapsing into run-on blocks, dark-mode arrow/container contrast loss, and layout blowouts appear only in the render — inspect rendered output before completing.

**Cross-format checks:**
- Every edge starts and ends on an actual rendered node or shape.
- Arrowheads visibly touch their intended targets in preview/render.
- All text, connectors, and container borders contrast with their immediate surface across the target themes (weak contrast in light or dark mode is a correctness failure).
- No overlapping lines reading as a single line.
- Containers are visually distinct from connectors.
- Diagram too crowded to verify → simplify or split.
- Preview shows detached connectors, mis-anchored labels, run-on wrapped blocks, or ambiguous targets → fix before completing.

Run format-specific validation and local CLI rendering (`mmdc`/`npx` or `drawio`, probing cross-platform before falling back to preview/manual review) per [references/mermaid.md](references/mermaid.md) and [references/drawio.md](references/drawio.md).

## Quality Bar

- Answer the actual question — never draw everything.
- Readable at a glance.
- Terminology consistent with surrounding code and docs.
- Abstraction level explicit; no mixed levels unless requested.
- Split crowded diagrams.
- Trust authoritative live sources (code, schemas, or connected external/MCP sources) over assumptions.
- No decorative complexity — leave the artifact easier to maintain after editing.
- Visually detached arrows, labels, or connectors are correctness bugs.
- Terminology a newcomer can decode: spell meaning into the label rather than leaning on project jargon the reader cannot resolve (`"checks cache before querying storage"`, not `"fast path"`); keep titles and headings plain.

## Checklist

- [ ] Snapped to the standard software diagram type for the question (unless the user requested another type or an existing diagram is updated in place); one view and abstraction level per diagram.
- [ ] Format matches request or preserves existing file format; no unrequested migration.
- [ ] Nodes, boundaries, and names reflect actual code, docs, or connected external sources — no invented dependencies.
- [ ] Format-specific rules in `references/mermaid.md` or `references/drawio.md` and visual/legend rules in `references/styling.md` satisfied.
- [ ] Diagram saved as UTF-8 (no BOM) in an established doc/diagram path, and nearest `README.md`/index updated if added or renamed.
- [ ] Rendered output inspected via local CLI (`mmdc`/`npx` or `drawio`) or preview/manual fallback noted; no detached arrows, contrast failures, or unmapped legend defaults.
