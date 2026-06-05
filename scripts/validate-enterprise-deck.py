#!/usr/bin/env python3
import html as html_lib
import re
import sys
from pathlib import Path


ALLOWED_LAYOUTS = {
    "ENT-COVER",
    "ENT-TOC-COMPACT",
    "ENT-TOC-EXTENDED",
    "ENT-CHAPTER",
    "ENT-SECTION",
    "ENT-CONTENT-1",
    "ENT-CONTENT-3",
    "ENT-CONTENT-4",
    "ENT-CONTENT-5",
    "ENT-CONTENT-6",
    "ENT-PROCESS",
    "ENT-COMPARE",
    "ENT-DATA",
    "ENT-IMAGE-TEXT",
    "ENT-IMAGE-ANNOTATION",
    "ENT-CASE",
    "ENT-PRACTICE",
    "ENT-SUMMARY",
    "ENT-CLOSING",
}
ALLOWED_DENSITY = {"low", "medium", "high"}
REQUIRED_ROUTE_FIELDS = ("slide_type", "item_count", "text_density", "priority")
OLD_STYLE_RE = re.compile(
    r"\b(h-hero|h-xl|h-statement|canvas-card|chrome-min|ascii-bg|kpi-hero|dot-mat|ring-mat|cross-mat|"
    r"card-ink|card-accent|frame-img|hero-img-wrap|hero-overlay-block|SWISS-COVER-ASCII|SWISS-CLOSING-ASCII)\b"
    r"|Magazine Web Ppt|Swiss Style|瑞士国际主义|电子杂志"
)


def attr(tag, name):
    match = re.search(rf'\b{name}="([^"]*)"', tag)
    return match.group(1) if match else ""


def plain_text(fragment):
    text = re.sub(r"<script\b[\s\S]*?</script>", " ", fragment, flags=re.I)
    text = re.sub(r"<style\b[\s\S]*?</style>", " ", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html_lib.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def cjk_weighted_length(text):
    total = 0.0
    for ch in text:
        if "\u4e00" <= ch <= "\u9fff":
            total += 1
        elif re.match(r"[A-Za-z0-9]", ch):
            total += 0.5
        elif ch.isspace():
            total += 0
        else:
            total += 0.3
    return int(total + 0.999)


def text_budget_for(density):
    if density == "low":
        return 220
    if density == "medium":
        return 500
    return 780


def parse_route(route):
    fields = {}
    for part in route.split(";"):
        if "=" not in part:
            continue
        key, value = part.split("=", 1)
        fields[key.strip()] = value.strip()
    return fields


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate-enterprise-deck.py <index.html>", file=sys.stderr)
        return 2

    deck_path = Path(sys.argv[1])
    html = deck_path.read_text(encoding="utf-8")
    deck_dir = deck_path.parent
    html_for_slides = re.sub(r"<!--[\s\S]*?-->", "", html)
    errors = []
    warnings = []

    if re.search(r"fonts\.(googleapis|gstatic)\.com", html, flags=re.I):
        errors.append("Deck references Google Fonts; enterprise decks must work without external font hosts.")
    if re.search(r"(unpkg\.com|cdn\.jsdelivr\.net|lucide@|lucide-static@)", html, flags=re.I):
        errors.append("Deck references an external Lucide/icon CDN; use inline SVG from assets/lucide-icons.json.")
    if re.search(r"\bdata-lucide\b", html, flags=re.I):
        errors.append("Deck contains data-lucide placeholders; Lucide icons must be inline SVG.")
    if re.search(r"https?://p\d+\.ssl\.qhimg\.com", html, flags=re.I):
        errors.append("Deck hotlinks remote 3D icons; copy selected icons to images/icons/3d/ instead.")
    if not re.search(r'\bdata-visual-resource="', html_for_slides):
        warnings.append("Deck contains no visual resources; use at least one 3D or Lucide icon unless the user requested text-only slides.")

    slide_re = re.compile(r'<section\b[^>]*class="[^"]*\bslide\b[^"]*"[^>]*>[\s\S]*?</section>', re.I)
    slides = []
    for idx, match in enumerate(slide_re.finditer(html_for_slides), start=1):
        slide_html = match.group(0)
        tag_match = re.search(r"<section\b[^>]*>", slide_html, flags=re.I)
        slides.append({"idx": idx, "html": slide_html, "tag": tag_match.group(0) if tag_match else ""})

    if not slides:
        errors.append('No <section class="slide"> pages found.')

    for slide in slides:
        idx = slide["idx"]
        slide_html = slide["html"]
        tag = slide["tag"]
        layout = attr(tag, "data-layout")
        slide_type = attr(tag, "data-slide-type")
        density = attr(tag, "data-text-density")
        title = attr(tag, "data-title")
        route = attr(tag, "data-route")

        if not layout:
            errors.append(f"Slide {idx}: missing data-layout.")
        elif layout not in ALLOWED_LAYOUTS:
            errors.append(f'Slide {idx}: data-layout="{layout}" is not registered for enterprise mode.')

        if not slide_type:
            errors.append(f"Slide {idx}: missing data-slide-type.")
        if not density:
            errors.append(f"Slide {idx}: missing data-text-density.")
        elif density not in ALLOWED_DENSITY:
            errors.append(f'Slide {idx}: data-text-density="{density}" must be low, medium, or high.')
        if not title:
            warnings.append(f"Slide {idx}: missing data-title; overview navigation will be less useful.")

        if not route:
            errors.append(f"Slide {idx}: missing data-route.")
        else:
            fields = parse_route(route)
            for field in REQUIRED_ROUTE_FIELDS:
                if not fields.get(field):
                    errors.append(f"Slide {idx}: data-route missing {field}.")
            if fields.get("text_density") and fields["text_density"] != density:
                warnings.append(
                    f'Slide {idx}: data-route text_density="{fields["text_density"]}" differs from data-text-density="{density}".'
                )
            if fields.get("slide_type") and fields["slide_type"] != slide_type:
                warnings.append(
                    f'Slide {idx}: data-route slide_type="{fields["slide_type"]}" differs from data-slide-type="{slide_type}".'
                )

        old_matches = sorted(set(match.group(0) for match in OLD_STYLE_RE.finditer(slide_html)))
        if old_matches:
            errors.append(f"Slide {idx}: contains old magazine/Swiss style residue: {', '.join(old_matches[:5])}.")

        for image_index, match in enumerate(re.finditer(r'<img\b[^>]*src="images/[^"]*"[^>]*>', slide_html, flags=re.I), start=1):
            if not re.search(r'\bdata-image-slot="', match.group(0)):
                errors.append(f"Slide {idx}: local image {image_index} missing data-image-slot.")

        if layout in {"ENT-IMAGE-TEXT", "ENT-IMAGE-ANNOTATION"} and not re.search(r'\bdata-image-slot="', slide_html):
            errors.append(f"Slide {idx}: {layout} requires an image with data-image-slot.")

        visual_groups = {}
        for visual_index, match in enumerate(re.finditer(r"<(img|svg)\b[^>]*>", slide_html, flags=re.I), start=1):
            name = match.group(1).lower()
            visual_tag = match.group(0)
            resource = attr(visual_tag, "data-visual-resource")
            group = attr(visual_tag, "data-visual-group")
            if group and resource:
                visual_groups.setdefault(group, set()).add(resource)

            if resource == "3d":
                if name != "img":
                    errors.append(f"Slide {idx}: 3D visual {visual_index} must be an <img>.")
                src = attr(visual_tag, "src")
                if not attr(visual_tag, "data-visual-id"):
                    errors.append(f"Slide {idx}: 3D visual {visual_index} missing data-visual-id.")
                if not re.search(r'\bdata-image-slot="', visual_tag):
                    errors.append(f"Slide {idx}: 3D visual {visual_index} missing data-image-slot.")
                if not src.startswith("images/icons/3d/"):
                    errors.append(f"Slide {idx}: 3D visual {visual_index} src must start with images/icons/3d/.")
                elif not (deck_dir / src).exists():
                    errors.append(f"Slide {idx}: 3D visual {visual_index} file does not exist: {src}.")
            elif resource == "lucide":
                if name != "svg":
                    errors.append(f"Slide {idx}: Lucide visual {visual_index} must be an inline <svg>.")
                if not attr(visual_tag, "data-icon"):
                    errors.append(f"Slide {idx}: Lucide visual {visual_index} missing data-icon.")
                if attr(visual_tag, "viewBox") != "0 0 24 24":
                    errors.append(f'Slide {idx}: Lucide visual {visual_index} must use viewBox="0 0 24 24".')
            elif resource:
                errors.append(f'Slide {idx}: unknown data-visual-resource="{resource}".')

        for group, resources in visual_groups.items():
            if len(resources) > 1:
                errors.append(f'Slide {idx}: data-visual-group="{group}" mixes visual resources: {", ".join(sorted(resources))}.')

        font_sizes = [float(size) for size in re.findall(r"font-size\s*:\s*(\d+(?:\.\d+)?)px", slide_html, flags=re.I)]
        tiny = [size for size in font_sizes if size < 14]
        if tiny:
            errors.append(f"Slide {idx}: uses font-size below 14px ({', '.join(f'{size:g}' for size in tiny)}px).")
        small = [size for size in font_sizes if 14 <= size < 16]
        if small:
            warnings.append(f"Slide {idx}: uses 14-15px text; only metadata/labels should be this small.")
        if re.search(r"font-size\s*:\s*(10px|11px|12px|13px)|max\(\s*(10px|11px|12px|13px)", slide_html, flags=re.I):
            errors.append(f"Slide {idx}: contains forbidden tiny text size.")

        if re.search(r"align-items\s*:\s*end|align-self\s*:\s*end|bottom\s*:\s*(0|2vh)|margin-top\s*:\s*auto", slide_html, flags=re.I):
            warnings.append(f"Slide {idx}: contains bottom/end positioning; visually confirm it stays above nav safe area.")

        weighted = cjk_weighted_length(plain_text(slide_html))
        if density in ALLOWED_DENSITY and weighted > text_budget_for(density):
            warnings.append(f"Slide {idx}: text weight {weighted} exceeds {density} budget {text_budget_for(density)}; consider higher density or split.")
        if weighted > 900:
            errors.append(f"Slide {idx}: text weight {weighted} is overflow; split the slide.")

        fit_re = re.compile(r'<[^>]+\bdata-fit="item"[^>]*>[\s\S]*?</(?:article|div|li)>', re.I)
        for item_index, match in enumerate(fit_re.finditer(slide_html), start=1):
            item_len = cjk_weighted_length(plain_text(match.group(0)))
            if item_len > 160:
                warnings.append(f"Slide {idx}: data-fit item {item_index} is long ({item_len}); use main-card or split.")

    if warnings:
        print("Warnings:", file=sys.stderr)
        for warning in warnings:
            print(f"- {warning}", file=sys.stderr)

    if errors:
        print("Enterprise deck validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Enterprise deck validation passed: {len(slides)} slide(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
