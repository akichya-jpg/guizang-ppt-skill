# Enterprise Layout Router

Use this router before writing any slide HTML. The goal is not to enumerate every possible page, but to turn supplied content into a stable content profile and choose the closest base layout.

## Required Planning Table

Before generating slides, produce this table in your working notes:

| Page | slide_type | item_count | text_density | media/data flags | layout | reason | text action | visual_resource | visual_query | image slot | data-route |
|---|---|---:|---|---|---|---|---|---|---|---|---|

Use the table to make layout choice explicit. Do not start writing HTML until every page has a layout, text action, visual resource decision, and `data-route`.

Every `data-route` must include at least:

- `slide_type`
- `item_count`
- `text_density`
- `priority`

Use semicolon-separated route fields, for example:

`slide_type=content;item_count=4;text_density=medium;priority=structure`

## Content Profile

Classify each page with these fields:

- `scene_type`: training, internal_report, product_intro, solution_material, data_report, case_promo.
- `slide_type`: cover, toc, chapter, concept, content, process, comparison, data, image, case, practice, summary, closing.
- `item_count`: number of peer items, bullets, cards, stages, modules, metrics, or examples.
- `text_density`: low, medium, high, overflow. See `references/text-fitting.md`.
- `has_image`: true when the page contains photo, screenshot, UI, diagram, or image placeholder.
- `has_data`: true when the page needs numeric hierarchy, KPI, benchmark, trend, ranking, or table-like content.
- `has_steps`: true when order matters.
- `has_comparison`: true when two states, options, before/after, or pros/cons are central.
- `priority`: conclusion, structure, image, data, practice.

## Routing Order

Apply rules in this order:

1. Structural pages first: cover, toc, chapter, summary, closing.
2. Required media/data pages: image, data, comparison, process.
3. Teaching-specific pages: concept, case, practice.
4. Generic content pages by `item_count`.
5. Text fitting fallback: if the selected layout cannot hold the text, switch layout or split page.

## Layout Map

| Condition | Preferred layout | Fallback |
|---|---|---|
| First page | `ENT-COVER` | none |
| 3-4 sections in course/report | `ENT-TOC-COMPACT` | `ENT-TOC-EXTENDED` |
| 5-9 sections | `ENT-TOC-EXTENDED` | split into two TOC pages |
| chapter start | `ENT-CHAPTER` | `ENT-SECTION` |
| one strong claim | `ENT-CONTENT-1` | `ENT-SUMMARY` |
| 3 peer ideas | `ENT-CONTENT-3` | `ENT-CONTENT-5` with one main card removed |
| 4 peer ideas | `ENT-CONTENT-4` | `ENT-COMPARE` if two-by-two opposition exists |
| 5 ideas | `ENT-CONTENT-5` | split 3+2 |
| 6 ideas | `ENT-CONTENT-6` | split 3+3 |
| 7+ ideas | split page | `ENT-TOC-EXTENDED` for dense index/list |
| ordered steps | `ENT-PROCESS` | split if more than 7 steps |
| before/after or option A/B | `ENT-COMPARE` | `ENT-CONTENT-4` |
| KPI, ranking, benchmark | `ENT-DATA` | `ENT-CONTENT-3` if data are only supporting |
| single image/screenshot + explanation | `ENT-IMAGE-TEXT` | `ENT-IMAGE-ANNOTATION` |
| image with callouts | `ENT-IMAGE-ANNOTATION` | split image and explanation |
| case narrative | `ENT-CASE` | `ENT-CONTENT-4` |
| learner task or workshop | `ENT-PRACTICE` | `ENT-CONTENT-1` |
| final recap | `ENT-SUMMARY` | `ENT-CLOSING` |

## Scenario Presets

- Training course: cover, toc, chapter, concept, process, case, practice, summary.
- Internal report: cover, toc, chapter, data, comparison, content, summary.
- Product intro: cover, toc, chapter, image-text, process, data, case, closing.
- Solution material: cover, toc, chapter, concept, process, comparison, case, summary.
- Data report: cover, toc, data, comparison, process, summary.
- Case promotion: cover, chapter, case, image-annotation, data, closing.

## Swiss-Inspired Visual Direction

The enterprise system should absorb Swiss principles without copying the old public Swiss theme:

- Strong grid and left/top content axis.
- High contrast through black panels, large numbers, and one accent color.
- Minimal geometry: straight lines, rectangular blocks, no decorative gradients.
- Asymmetry with stable navigation: every content slide keeps module/page metadata.
- Contrast highlights the learning or reporting priority, not every element.

## Failure Rules

- If `item_count > 6`, split unless the page is explicitly a dense index.
- If one item is much longer than the others, make it the main card or split it.
- If a page has both long text and a large image, split or use annotation callouts.
- If a layout needs font sizes below the limits in `text-fitting.md`, the layout is wrong.
- If a page cannot produce a truthful `data-route`, the content has not been profiled enough; return to the planning table before generating HTML.
- If a page uses icons, apply `references/visual-resources.md` before writing HTML.
