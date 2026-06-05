# Text Fitting System

The default policy is: preserve the user's wording as much as possible, then split or restructure, and only lightly rewrite when the page still cannot fit.

## Density Classification

Use CJK character count as the primary estimate. Count English words as roughly 2 CJK characters.

| Density | Typical text budget per slide | Use |
|---|---:|---|
| low | up to 180 CJK chars | hero, chapter, strong claim |
| medium | 181-420 CJK chars | normal content, case, process |
| high | 421-700 CJK chars | dense report page, compact list |
| overflow | 701+ CJK chars | split or move detail to another slide |

These budgets include title, body, bullets, labels, and captions. They are not exact typography metrics; they are routing guards.

## Minimum Type Rules

- Main body text: at least 18px.
- Card/list/step/caption text: at least 16px.
- Metadata, labels, axis labels: at least 14px.
- Do not use 10px, 11px, 12px, or 13px text in generated slides.
- If text does not fit at these sizes, change layout or split page.

## Fitting Order

Apply this sequence:

1. Keep original text.
2. Break long titles into two lines.
3. Move secondary detail from title to subtitle/body.
4. Switch to a layout with more text capacity.
5. Group related items.
6. Split into multiple slides.
7. Lightly rewrite only if the user did not require exact wording.

## Title Rules

- Title 1 line: best for up to 12 Chinese characters.
- Title 2 lines: acceptable for up to 24 Chinese characters total.
- Longer titles: shorten the visible title and preserve the full wording in body or speaker context.
- Do not center long training/report titles. Keep them on the left/top content axis.

## Item Rules

| Item count | Preferred handling |
|---:|---|
| 1 | conclusion + detail, large contrast |
| 2 | comparison or two-column explanation |
| 3 | three strong cards |
| 4 | two-by-two grid |
| 5 | one main card + four secondary cards |
| 6 | compact two-by-three matrix |
| 7+ | split page or dense grouped list |

If item lengths vary:

- longest item becomes the main card;
- short items become secondary cards;
- if two items are long, split into two pages;
- do not force equal card text length by shrinking fonts.

## Paragraph Rules

- Avoid large paragraphs on slides. Convert long prose into grouped points.
- A normal content paragraph should be no more than 2-3 display lines.
- If the user provides full prose, preserve the original meaning but display only the presentation version.
- When exact wording matters, split the prose across slides instead of rewriting.

## Light Rewrite Rules

Allowed only after layout switch and split options are considered:

- Preserve facts, named entities, numbers, dates, product names, and conclusions.
- Remove filler and repeated setup.
- Convert long sentences to short clauses.
- Do not invent claims, examples, or metrics.
- Do not change the user's position or tone.

## Overflow Signals

Treat these as automatic split signals:

- More than 700 CJK-weighted characters on one page.
- More than 6 peer content items.
- A single item body over 140 CJK-weighted characters.
- Title over 30 Chinese characters and body also medium/high density.
- Image plus more than 420 CJK-weighted characters.
