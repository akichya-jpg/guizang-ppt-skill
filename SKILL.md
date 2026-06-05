---
name: enterprise-ppt-skill
description: "生成企业内部专属 HTML PPT / 演示文稿 / 幻灯片：当用户说做PPT、生成PPT、做汇报材料、培训课件、产品介绍、方案材料、数据报告、宣传案例，或提供文案/大纲/PPTX/文档要求转成结构清晰、版式统一、适合演示汇报的单文件 HTML PPT 时使用。默认使用企业模板、版式路由、文字适配和校验流程，自动选择布局并避免文字溢出、小字号、图片槽位错误和旧风格残留。"
---

# Enterprise PPT Skill

## What This Skill Does

Generate a single-file horizontal HTML deck for enterprise scenarios:

- PPT, presentations, slide decks, reports, and briefing materials
- training courseware
- internal reports
- product introductions
- solution materials
- data reports
- promotional case studies

The visual direction is enterprise-owned: strong grid, strong contrast, large type hierarchy, asymmetric composition, straight modules, hairline rules, and one accent color. Do not expose the old magazine/Swiss style choice to users. The legacy files remain only as reference assets for migration and repair.

## Default Output

- Output format: single HTML deck.
- Template: `assets/template-enterprise.html`.
- Motion/navigation: built into the template.
- Output path: `output/<source-file-stem-or-deck-title>/index.html`.
- If the output directory exists, append `-v2`, `-v3`, and so on.
- Images: relative paths under `images/`.
- 3D icons copied into deck outputs: relative paths under `images/icons/3d/`.
- Lucide icons: inline SVG from `assets/lucide-icons.json`.
- QA screenshots or visual artifacts: relative paths under `qa/`.
- Primary validation: `scripts/validate-enterprise-deck.mjs`.
- Fallback validation: `scripts/validate-enterprise-deck.py`.

Do not create PPTX unless the user explicitly asks for a separate PowerPoint workflow.

## Required References

Load only what the task needs:

- Layout routing: `references/enterprise-layout-router.md`
- Text fitting: `references/text-fitting.md`
- Layout skeletons: `references/layouts-enterprise.md`
- Final QA: `references/checklist-enterprise.md`
- Media and image generation rules: `references/media-enterprise.md`
- Visual resources: `references/visual-resources.md`

Avoid loading `legacy/` unless the user explicitly asks to repair or migrate an old deck. New enterprise decks must not use legacy public visual identities, old prompts, or old class names.

## Workflow

### 1. Use the fast path when content is complete

If the user provides complete content, a PPTX, a document, an outline, or a pasted draft, do not ask routine setup questions. Go directly to:

`content extraction -> content profile -> layout routing -> visual resource routing -> text fitting -> HTML generation -> validation`

Use the default assumptions below unless the user gives stronger constraints.

### 2. Clarify only high-impact missing inputs

If the user already provides content, proceed. Ask only when missing information changes the deck substantially:

- audience and scenario
- desired page count or presentation duration
- whether original wording must be preserved exactly
- image/screenshot availability
- enterprise visual references, if already available

Default assumptions:

- preserve original wording as much as possible
- split pages before rewriting
- use the neutral enterprise visual tokens until brand style is provided

### 3. Profile the content before writing HTML

Read `references/enterprise-layout-router.md`.

Create a planning table in working notes before writing any slide HTML:

`page -> slide_type -> item_count -> text_density -> media/data flags -> layout -> reason -> text action -> visual_resource -> visual_query -> image slot -> data-route`

This is a hard gate: do not generate HTML until every planned page has a layout, text action, and `data-route`.

Every generated slide must have:

- `data-layout`
- `data-slide-type`
- `data-text-density`
- `data-title`
- `data-route`

Each `data-route` must include at least:

- `slide_type`
- `item_count`
- `text_density`
- `priority`

### 4. Fit text before choosing final layout

Before fitting final text, read `references/visual-resources.md` when the deck can benefit from icons.

Rules:

- Use 3D icons only for primary visual anchors, product/capability modules, cases, KPI visual cards, and complete equal-card groups with local 3D matches.
- Use Lucide inline SVG for process, status, checklist, comparison, risk, practice, directory, and small semantic helper icons.
- Every generated deck should include at least one visual resource unless the user explicitly asks for text-only output.
- Never use icon CDNs, remote 3D URLs, or `<i data-lucide>`.
- Copy selected 3D icons into `output/<deck>/images/icons/3d/` before referencing them.
- Do not mix 3D and Lucide within one equal-rank `data-visual-group`.

Read `references/text-fitting.md`.

Rules:

- Keep original text first.
- Prefer changing layout, grouping, or splitting.
- Lightly rewrite only when the page still cannot fit.
- Never solve overflow by using tiny text.
- Body text must remain presentation-readable.

### 5. Build from enterprise layout skeletons

Read `references/layouts-enterprise.md`.

Create the deck at `output/<source-file-stem-or-deck-title>/index.html`. If that directory exists, use the next versioned directory such as `output/<name>-v2/index.html`. Copy `assets/template-enterprise.html` to the target deck path, replace the required title placeholder, and insert generated slides at `<!-- SLIDES_HERE -->`.

Use the registered enterprise layout IDs:

`ENT-COVER`, `ENT-TOC-COMPACT`, `ENT-TOC-EXTENDED`, `ENT-CHAPTER`, `ENT-SECTION`, `ENT-CONTENT-1`, `ENT-CONTENT-3`, `ENT-CONTENT-4`, `ENT-CONTENT-5`, `ENT-CONTENT-6`, `ENT-PROCESS`, `ENT-COMPARE`, `ENT-DATA`, `ENT-IMAGE-TEXT`, `ENT-IMAGE-ANNOTATION`, `ENT-CASE`, `ENT-PRACTICE`, `ENT-SUMMARY`, `ENT-CLOSING`.

Do not invent one-off layout names. If none fits, split the content or choose the closest registered structure.

### 6. Image and screenshot handling

Read `references/media-enterprise.md`.

For local images, every `<img src="images/...">` must include `data-image-slot`.

Recommended slots:

- `ent-cover-16x9`
- `ent-image-text-16x10`
- `ent-annotation-16x9`
- `ent-data-21x9`
- `ent-case-16x9`

Use rectangular image containers, no shadows, no decorative rounded frames. For screenshots, preserve content fidelity first; only redesign when the user requests it or the source cannot fit a useful slot.

### 7. Validate and visually inspect

Run the Node validator first:

```bash
node <SKILL_ROOT>/scripts/validate-enterprise-deck.mjs path/to/index.html
```

If Node.js is unavailable, run the Python fallback:

```bash
python3 <SKILL_ROOT>/scripts/validate-enterprise-deck.py path/to/index.html
```

Then open the HTML and inspect every slide:

- no text overflow
- no tiny text
- no external font dependency
- no external icon dependency
- no remote 3D icon hotlink
- no `data-lucide` placeholders
- no content under the pagination controls
- image slots are correct
- layout choice matches content shape
- the deck feels like one enterprise system

Read `references/checklist-enterprise.md` before delivery.

## Legacy Boundary

This skill is based on the original `guizang-ppt-skill` project. Keep the proven mechanics: HTML deck, navigation, template copying, layout skeletons, image-slot discipline, validation, and QA. Replace the old outward visual identities with the enterprise system.

Legacy magazine and Swiss resources live under `legacy/`. They are not part of the default enterprise generation path and should be loaded only for explicit old-deck repair or migration.

Do not write provenance, sponsor information, old style names, or legacy project branding into generated decks.
