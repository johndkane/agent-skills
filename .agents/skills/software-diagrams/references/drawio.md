# draw.io Reference

Use when a diagram needs canvas-style editing, manual positioning, or richer mixed layouts than Mermaid handles.

## Minimal File Structure

Prefer uncompressed XML:

```xml
<mxfile host="app.diagrams.net" compressed="false">
  <diagram name="Page-1" id="page-1">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1100" pageHeight="850" background="#ffffff" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

Always set the page background color explicitly. Never assume a light editor canvas means a white page in dark mode.

## Raw XML Requirements

Treat raw-XML draw.io files as a strict schema:

- UTF-8 no BOM.
- `compressed="false"` for raw XML.
- `<diagram>` must have exactly one child: `<mxGraphModel>`.
- No comments inside `<diagram>`.
- No stray text nodes, unknown tags, or whitespace-only content inside `<diagram>` or `<root>` beyond normal XML formatting.
- `<root>` contains only `<mxCell>` elements.
- Keep the two base cells:
  - `<mxCell id="0" />`
  - `<mxCell id="1" parent="0" />`
- After base cells: only valid `<mxCell>` elements.
- No mixing raw XML with encoded fragments, partial encoding, or base64 payloads.
- No XML declarations for raw files.

If draw.io shows an `atob` decoding error for a raw-XML file, treat it as a parser failure first, not an encoding problem.

## Editing Existing Encoded Files

Projects may have `.drawio` files not stored as readable raw XML:

- `compressed="true"` → `<diagram>` content is a compressed/encoded payload, not directly editable.
- Some files need decoding before safe source edits.
- Maintenance: decode to raw XML first, inspect/edit the real `mxGraphModel`, then decide whether to keep the original format or normalize to `compressed="false"`.
- No structural edits against compressed payload text directly.

When editing an existing encoded file:

1. Detect: raw XML or encoded/compressed?
2. Encoded/compressed → decode to raw XML first.
3. Make structural edits against the decoded `mxGraphModel`.
4. Validate raw XML structure + rendering.
5. Preserve the original format only when the project depends on it or the user explicitly wants it; otherwise prefer `compressed="false"`.

If the payload cannot be decoded, never guess edits inside encoded content.

## Common Shape Pattern

Each visible shape is an `mxCell` with:

- `vertex="1"` for a node
- `edge="1"` for a connector
- `parent="1"` on normal page content
- `mxGeometry` child

Typical rectangle node:

```xml
<mxCell id="api" value="API" style="rounded=1;whiteSpace=wrap;html=1;" vertex="1" parent="1">
  <mxGeometry x="320" y="140" width="140" height="60" as="geometry" />
</mxCell>
```

Typical connector:

```xml
<mxCell id="edge-client-api" style="endArrow=block;html=1;rounded=0;" edge="1" parent="1" source="client" target="api">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
```

Prefer explicit `source`/`target` IDs — they survive later layout edits.

## Layout Heuristics

- Primary flow left-to-right or top-to-bottom consistently.
- Align sibling nodes to common `x` or `y` coordinates.
- Leave whitespace for later edits.
- Use containers sparingly; group only when grouping conveys meaning.
- Use containers/section backgrounds for environments, trust zones, bounded contexts, and infrastructure layers when distinctions matter.
- Match draw.io visual notation to the standard diagram type chosen in `SKILL.md`: swimlanes for cross-actor activity/runbook workflows, lifelines and message arrows for sequence diagrams, entity tables with cardinality endpoints for ERDs, state boxes with event-labeled transitions for state machines, nested boundary containers for C4/component and deployment diagrams, nested VPC/subnet/region frames with protocol/port and failover labels for network & infrastructure topologies, dashed trust-boundary frames with cylinder stores for DFDs, broker/queue nodes with retry/DLQ branches for messaging topologies, and left-to-right stage lanes with gate markers for CI/CD and telemetry pipelines.

## Editing Rules

- Keep IDs stable in existing files.
- Add only cells needed for the requested change.
- Readable numeric coordinates on a loose grid (10 or 20 px).
- Prefer simple built-in styles: `rounded=1`, `whiteSpace=wrap`, `html=1`, `endArrow=block`.
- No compressed payloads for new files unless compatibility requires it.
- One page unless the user asks for more.
- Preserve existing page ID + root structure when editing.
- Hand-editable XML over tool-generated churn.
- No XML comments inside `<diagram>`, `<mxGraphModel>`, or `<root>`.
- No non-`mxCell` elements inside `<root>`.
- No stray text nodes inside `<diagram>` or `<root>`.
- Prefer connectors with explicit `source`/`target` IDs.
- After editing: preview and verify arrowheads visibly land on intended shape edges.
- After moving containers/groups: verify routed connectors still attach to intended targets.
- Connector targets a broad container and renders poorly → connect to a nearby concrete node or add a small anchor node.
- Explicit connector stroke/arrow colors contrasting with the page background; no white/near-white connector styling on light pages.
- Always set an explicit page background color for new diagrams; never rely on dark/light editor defaults.
- All draw.io text contrasts with its local surface: node text, container titles, notes, legends, connector labels.
- No white/near-white text on light areas/fills/labels; no dark text on dark fills.
- Transparent labels: only for non-connector text on a known page background or inside a filled shape with sufficient contrast.
- Transparent labels → set `Background Style = None` so draw.io uses the SVG/text fallback instead of the theme-dependent HTML label layer.
- Source-level rendering rule: `Background Style = None` changes the label rendering path so transparent text resolves against the page, not the editor canvas.
- Hand-editing XML for transparent non-connector labels → set `labelBackgroundColor=none;` so the label reveals the page background instead of a theme-colored plate.
- Label crosses connectors, mixed fills, or busy areas → do not rely on transparency alone; keep the label near the connector segment/branch it explains and use a dedicated label vertex with a light neutral fill at ~70% `fillOpacity` so the page and nearby constructs still show through.
- Edge labels, branch labels (`Yes`/`No`), and connector-adjacent annotations → dedicated semi-opaque label-vertex treatment is **required** even when the underlying page is otherwise readable.
- Connector-label text color must contrast with the label fill; no white/near-white text on light neutral label fills.
- Never assume `labelBackgroundColor` with nominal opacity renders translucently for connector labels. Use a separate label vertex with explicit `fillOpacity=70`, `opacity=100`, `textOpacity=100`, `Background Style = None`, and remove the border unless it carries meaning.
- Dark diagrams.net editor: under-specified labels produce black plates, black rectangles, or canvas punch-through. Fix: set page background first → `Background Style = None` → adjust label styling only if needed.
- Edge label patterns (pick one):
  - Separate small label vertex near the connector: `fillOpacity=70`, readable text color, `Background Style = None`, little/no border.
  - Inline edge label only when preview confirms the label background is actually translucent (not just light-colored or opaque).
- Branch labels (`Yes`/`No`, success/failure, protocol annotations): keep anchored at the branch with a local semi-opaque background rather than moving them to a quieter location.
- Dense diagrams → use the separate label vertex pattern unless a simpler inline label passes all required render checks.

## XML Safety Checklist

Before a raw-XML `.drawio` file is complete:

- UTF-8 no BOM
- No comments inside `<diagram>`
- `<diagram>` contains only `<mxGraphModel>`
- `<root>` contains only `<mxCell>`
- Connector strokes/arrowheads visibly contrast with the page background
- All text visibly contrasts with immediate page, fill, or local label surface
- Connector-label text contrasts with label fill + page background
- All HTML in `value=` attributes escaped
- No stray text nodes or unknown tags
- Every `id` unique
- Every `parent` points to an existing cell
- Every edge `source`/`target` points to an existing cell
- Every vertex has an `mxGeometry` child with `as="geometry"`

Any failure → fix XML structure before troubleshooting rendering.

## Local CLI Validation

- Check for a local `drawio`, `draw.io`, or `diagrams.net` executable before relying on manual inspection.
- Probe cross-platform: `PATH` → package-manager shims → OS app install locations.
- Windows fallbacks: Scoop shims, Chocolatey `bin`, `%AppData%\npm` wrappers, explicit desktop-app install folders.
- macOS fallbacks: `/opt/homebrew/bin`, `/usr/local/bin`, `/Applications/draw.io.app`, `/Applications/diagrams.net.app`, `~/Applications`.
- Linux fallbacks: `~/.local/bin`, `/usr/local/bin`, `/usr/bin`, `/snap/bin`, Flatpak exports, AppImage paths.
- Available → inspect `--help` when needed and use the narrowest local export/render command that validates the `.drawio` file.
- Validate the exact final file, not a reconstructed copy.
- No local draw.io CLI → fall back to diagrams.net preview + manual XML review of changed connectors, labels, and page settings; note that CLI validation was unavailable.
