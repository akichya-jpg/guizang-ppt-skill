# Enterprise Deck Checklist

Run this checklist after generation and before delivery.

## Required Checks

- Every slide has `data-layout`, `data-slide-type`, `data-text-density`, and `data-title`.
- Every slide has `data-route` with `slide_type`, `item_count`, `text_density`, and `priority`.
- Every slide follows the planning table from `enterprise-layout-router.md`.
- No old magazine or Swiss public-style classes are used in generated slide markup.
- No external font hosts are referenced; enterprise decks must work offline and in intranet environments.
- No external icon hosts are referenced; Lucide must be inline SVG and 3D icons must be copied locally.
- At least one `data-visual-resource` appears in the deck unless the user explicitly requested text-only slides.
- No `<i data-lucide>` placeholders remain in generated HTML.
- Every 3D icon uses `src="images/icons/3d/..."`, `data-visual-resource="3d"`, `data-visual-id`, and `data-image-slot`.
- Every Lucide SVG uses `data-visual-resource="lucide"` and `data-icon`.
- Equal-rank groups with `data-visual-group` do not mix 3D and Lucide.
- Main content stays above the bottom navigation safe area.
- Body text is at least 18px; card/caption/list text at least 16px; meta text at least 14px.
- Long text is grouped or split; there is no wall of tiny text.
- Local images use `data-image-slot` and match the selected layout slot.
- Image containers are rectangular, no shadow, no decorative frame unless content requires a line.
- High contrast is used for the primary point only; the whole slide should not become visually noisy.
- Titles stay on the left/top content axis except deliberate cover/closing statements.

## Commands

```bash
node <SKILL_ROOT>/scripts/validate-enterprise-deck.mjs path/to/index.html
python3 <SKILL_ROOT>/scripts/validate-enterprise-deck.py path/to/index.html
rg -n "font-size\s*:\s*(10px|11px|12px|13px)|fonts\.googleapis|fonts\.gstatic|unpkg\.com|cdn\.jsdelivr|data-lucide|p[0-9]\.ssl\.qhimg\.com" path/to/index.html
rg -n "data-layout|data-slide-type|data-text-density|data-route" path/to/index.html
```

## Visual QA

Open the HTML in a browser and inspect every slide at 100% zoom:

- Text does not overflow or collide.
- No content touches the pagination area.
- A viewer can identify the page type within 2 seconds.
- Content shape matches the layout: steps look ordered, comparisons look paired, images have enough space.
- The deck feels like one system: same chrome, same grid, same contrast logic.
