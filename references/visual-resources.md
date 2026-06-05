# Visual Resources

Use visual resources as part of layout routing. They should clarify the slide, not decorate it.

Every generated deck should include at least one visual resource unless the user explicitly asks for text-only output. A deck that contains only icon CSS but no actual `data-visual-resource` markup should be revised before delivery.

## Required Planning Fields

Add these fields to the planning table when a slide can use icons:

`visual_resource -> visual_query -> visual_group -> visual_action`

- `visual_resource`: `none`, `3d`, or `lucide`.
- `visual_query`: the semantic query used to resolve a 3D icon or Lucide icon.
- `visual_group`: shared group id for equal-rank cards, for example `capabilities`.
- `visual_action`: `use-3d`, `use-lucide`, `copy-3d`, `inline-lucide`, or `none`.

## 3D Icons

Use 3D icons for primary visual anchors:

- cover and chapter visual anchors
- product intro and solution capability pages
- case pages
- capability cards, module overview cards, and KPI visual cards

Recommended sizes: 128-160px for cover and closing anchors, 72-96px for capability cards, and 48-56px for compact directory or agenda cards when text needs priority.

Before choosing a 3D icon, query `assets/3d-icons.manifest.json` with the slide title, card title, and keywords. If a match exists and `assets/3d-icons/<fileName>` exists, copy it to the deck output:

`output/<deck>/images/icons/3d/<fileName>`

Generated HTML must reference only the copied local file:

```html
<img class="e-3d-icon"
  src="images/icons/3d/大模型.png"
  data-visual-resource="3d"
  data-visual-id="大模型"
  data-visual-group="cover"
  data-image-slot="ent-icon-3d-96"
  alt="大模型 3D 图标">
```

Never reference a remote `original` URL in generated HTML.

## Lucide Icons

Use Lucide for small semantic structure:

- process steps
- checklists
- comparison labels
- risk, status, and reminder notes
- practice pages
- table or directory helpers
- dense text slides where 3D would compete with content

Lucide icons must be inline SVG from `assets/lucide-icons.json`, not a CDN and not `<i data-lucide>`.

```html
<svg class="e-lucide e-lucide-24"
  data-visual-resource="lucide"
  data-icon="target"
  data-visual-group="metric-signals"
  viewBox="0 0 24 24"
  aria-hidden="true">
  <!-- inline Lucide paths -->
</svg>
```

## Routing Rules

- If a page needs a main visual anchor, try 3D first.
- If the visual is a process, status, warning, comparison, or small helper, use Lucide.
- If `text_density=high`, prefer Lucide or no icon.
- Do not leave an entire normal enterprise deck without any visual resource; use one 3D anchor or a small Lucide semantic marker where it strengthens comprehension.
- In a group of equal cards, do not mix 3D and Lucide.
- Use 3D for the whole group only when every equal card has a confident local 3D match.
- If any equal card lacks a confident local 3D match, use Lucide for the whole group.

## Fallbacks

- Manifest hit + local PNG exists: use 3D and copy it into the deck.
- Manifest hit + local PNG missing: warn and use Lucide.
- No manifest hit: use Lucide.
- No Lucide match: omit the icon; do not invent SVG.

## Required Checks

- No `unpkg.com`, `cdn.jsdelivr.net`, `lucide` CDN, Google Fonts, or remote 3D host in generated HTML.
- At least one `data-visual-resource` appears unless the user asked for text-only output.
- No `data-lucide` placeholders.
- Every 3D `<img>` must have `data-visual-resource="3d"`, `data-visual-id`, and `data-image-slot`.
- Every Lucide `<svg>` must have `data-visual-resource="lucide"` and `data-icon`.
- Every `data-visual-group` must use one resource type only.
