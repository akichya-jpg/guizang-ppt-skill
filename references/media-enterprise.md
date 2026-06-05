# Enterprise Media Rules

Use this file for screenshots, photos, diagrams, and AI-generated images in enterprise decks. Do not use the old magazine or Swiss prompt styles for new enterprise decks.

## Media Principles

- Media is evidence, not decoration.
- Use rectangular containers, no shadows, no rounded frames.
- Match the slide's grid and image slot before preparing the asset.
- Preserve screenshot fidelity unless the user asks for redesign.
- Do not generate title bars, page chrome, page numbers, logos, borders, or presentation frames inside the image.

## Standard Slots

| Slot | Ratio | Use |
|---|---|---|
| `ent-cover-16x9` | 16:9 | cover visual, if needed |
| `ent-image-text-16x10` | 16:10 | product/UI screenshot plus explanation |
| `ent-annotation-16x9` | 16:9 | diagram or screenshot with callouts |
| `ent-data-21x9` | 21:9 | wide data or system visual |
| `ent-case-16x9` | 16:9 | case photo or scene |

Every local image must include `data-image-slot`.

## Screenshot Handling

1. Choose the slide layout first.
2. Choose the image slot and target ratio.
3. If the screenshot is readable at that ratio, preserve it with padding/cropping only.
4. If the screenshot is long, narrow, or dense, split it or create a simplified diagram.
5. Redesign screenshots only when asked or when the original cannot be made legible.

## AI Image Prompt Pattern

Use short prompts. Specify content, function, enterprise visual system, ratio, and exclusions.

Template:

```text
Create a clean enterprise presentation visual for [topic/function]. Strong grid, high contrast, rectangular modules, black/white/gray with one accent color [accent], minimal hairline rules, no gradients, no shadows, no rounded cards, no decorative background. Ratio: [16:9/16:10/21:9]. Keep the center safe area clear and readable. No title, footer, logo, page chrome, page number, border, or signature.
```

For diagrams:

```text
Create a clean enterprise diagram explaining [process/system/comparison]. Use short Chinese labels, rectangular blocks, straight connectors, strong hierarchy, black/white/gray plus one accent color [accent]. Ratio: [16:9/16:10/21:9]. Keep labels brief and readable. No 3D, cartoon, gradient, shadow, logo, title, footer, or presentation frame.
```

For case visuals:

```text
Create a realistic enterprise case visual showing [scene]. Professional, documentary but restrained, high contrast, clean composition, enough negative space for slide text. Ratio: 16:9. No stock-photo exaggeration, no logo, no fake UI, no title, no border.
```
