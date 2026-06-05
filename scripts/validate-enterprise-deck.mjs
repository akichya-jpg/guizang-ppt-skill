#!/usr/bin/env node
import { existsSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';

const file = process.argv[2];

if (!file) {
  console.error('Usage: node scripts/validate-enterprise-deck.mjs <index.html>');
  process.exit(2);
}

const html = readFileSync(file, 'utf8');
const deckDir = dirname(file);
const htmlForSlides = html.replace(/<!--[\s\S]*?-->/g, '');
const errors = [];
const warnings = [];

if (/fonts\.(googleapis|gstatic)\.com/i.test(html)) {
  errors.push('Deck references Google Fonts; enterprise decks must work without external font hosts.');
}
if (/(unpkg\.com|cdn\.jsdelivr\.net|lucide@|lucide-static@)/i.test(html)) {
  errors.push('Deck references an external Lucide/icon CDN; use inline SVG from assets/lucide-icons.json.');
}
if (/\bdata-lucide\b/i.test(html)) {
  errors.push('Deck contains data-lucide placeholders; Lucide icons must be inline SVG.');
}
if (/https?:\/\/p\d+\.ssl\.qhimg\.com/i.test(html)) {
  errors.push('Deck hotlinks remote 3D icons; copy selected icons to images/icons/3d/ instead.');
}
if (!/\bdata-visual-resource="/.test(htmlForSlides)) {
  warnings.push('Deck contains no visual resources; use at least one 3D or Lucide icon unless the user requested text-only slides.');
}

const allowedLayouts = new Set([
  'ENT-COVER',
  'ENT-TOC-COMPACT',
  'ENT-TOC-EXTENDED',
  'ENT-CHAPTER',
  'ENT-SECTION',
  'ENT-CONTENT-1',
  'ENT-CONTENT-3',
  'ENT-CONTENT-4',
  'ENT-CONTENT-5',
  'ENT-CONTENT-6',
  'ENT-PROCESS',
  'ENT-COMPARE',
  'ENT-DATA',
  'ENT-IMAGE-TEXT',
  'ENT-IMAGE-ANNOTATION',
  'ENT-CASE',
  'ENT-PRACTICE',
  'ENT-SUMMARY',
  'ENT-CLOSING',
]);

const allowedDensity = new Set(['low', 'medium', 'high']);
const requiredRouteFields = ['slide_type', 'item_count', 'text_density', 'priority'];
const oldStyleRe = /\b(h-hero|h-xl|h-statement|canvas-card|chrome-min|ascii-bg|kpi-hero|dot-mat|ring-mat|cross-mat|card-ink|card-accent|frame-img|hero-img-wrap|hero-overlay-block|SWISS-COVER-ASCII|SWISS-CLOSING-ASCII)\b|Magazine Web Ppt|Swiss Style|瑞士国际主义|电子杂志/g;
const slideRe = /<section\b[^>]*class="[^"]*\bslide\b[^"]*"[^>]*>[\s\S]*?<\/section>/g;
const slides = [...htmlForSlides.matchAll(slideRe)].map((m, idx) => ({
  idx: idx + 1,
  html: m[0],
  tag: m[0].match(/<section\b[^>]*>/)?.[0] ?? '',
}));

if (!slides.length) {
  errors.push('No <section class="slide"> pages found.');
}

function attr(tag, name) {
  return tag.match(new RegExp(`\\b${name}="([^"]*)"`))?.[1] ?? '';
}

function plainText(fragment) {
  return fragment
    .replace(/<script\b[\s\S]*?<\/script>/gi, '')
    .replace(/<style\b[\s\S]*?<\/style>/gi, '')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/g, ' ')
    .replace(/&[a-z]+;/gi, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function cjkWeightedLength(text) {
  let total = 0;
  for (const ch of text) {
    if (/[\u4e00-\u9fff]/.test(ch)) total += 1;
    else if (/[A-Za-z0-9]/.test(ch)) total += 0.5;
    else if (/\s/.test(ch)) total += 0;
    else total += 0.3;
  }
  return Math.ceil(total);
}

function parseRoute(route) {
  const fields = new Map();
  for (const part of route.split(';')) {
    const [rawKey, ...rawValue] = part.split('=');
    const key = rawKey?.trim();
    const value = rawValue.join('=').trim();
    if (key) fields.set(key, value);
  }
  return fields;
}

function collectTags(fragment) {
  return [...fragment.matchAll(/<(img|svg)\b[^>]*>/gi)].map((m) => ({
    name: m[1].toLowerCase(),
    tag: m[0],
  }));
}

function textBudgetFor(density) {
  if (density === 'low') return 220;
  if (density === 'medium') return 500;
  return 780;
}

slides.forEach((slide) => {
  const layout = attr(slide.tag, 'data-layout');
  const slideType = attr(slide.tag, 'data-slide-type');
  const density = attr(slide.tag, 'data-text-density');
  const title = attr(slide.tag, 'data-title');
  const route = attr(slide.tag, 'data-route');

  if (!layout) errors.push(`Slide ${slide.idx}: missing data-layout.`);
  else if (!allowedLayouts.has(layout)) errors.push(`Slide ${slide.idx}: data-layout="${layout}" is not registered for enterprise mode.`);

  if (!slideType) errors.push(`Slide ${slide.idx}: missing data-slide-type.`);
  if (!density) errors.push(`Slide ${slide.idx}: missing data-text-density.`);
  else if (!allowedDensity.has(density)) errors.push(`Slide ${slide.idx}: data-text-density="${density}" must be low, medium, or high.`);
  if (!title) warnings.push(`Slide ${slide.idx}: missing data-title; overview navigation will be less useful.`);
  if (!route) {
    errors.push(`Slide ${slide.idx}: missing data-route.`);
  } else {
    const fields = parseRoute(route);
    for (const field of requiredRouteFields) {
      if (!fields.get(field)) errors.push(`Slide ${slide.idx}: data-route missing ${field}.`);
    }
    if (fields.get('text_density') && fields.get('text_density') !== density) {
      warnings.push(`Slide ${slide.idx}: data-route text_density="${fields.get('text_density')}" differs from data-text-density="${density}".`);
    }
    if (fields.get('slide_type') && fields.get('slide_type') !== slideType) {
      warnings.push(`Slide ${slide.idx}: data-route slide_type="${fields.get('slide_type')}" differs from data-slide-type="${slideType}".`);
    }
  }

  const oldMatches = [...slide.html.matchAll(oldStyleRe)].map((m) => m[0]);
  if (oldMatches.length) {
    errors.push(`Slide ${slide.idx}: contains old magazine/Swiss style residue: ${[...new Set(oldMatches)].slice(0, 5).join(', ')}.`);
  }

  const localImages = [...slide.html.matchAll(/<img\b[^>]*src="images\//g)];
  localImages.forEach((match, imageIndex) => {
    const tag = slide.html.slice(match.index, slide.html.indexOf('>', match.index) + 1);
    if (!/\bdata-image-slot="/.test(tag)) {
      errors.push(`Slide ${slide.idx}: local image ${imageIndex + 1} missing data-image-slot.`);
    }
  });

  if ((layout === 'ENT-IMAGE-TEXT' || layout === 'ENT-IMAGE-ANNOTATION') && !/\bdata-image-slot="/.test(slide.html)) {
    errors.push(`Slide ${slide.idx}: ${layout} requires an image with data-image-slot.`);
  }

  const visualGroups = new Map();
  const visualTags = collectTags(slide.html);
  visualTags.forEach(({ name, tag }, visualIndex) => {
    const resource = attr(tag, 'data-visual-resource');
    const group = attr(tag, 'data-visual-group');
    if (group && resource) {
      if (!visualGroups.has(group)) visualGroups.set(group, new Set());
      visualGroups.get(group).add(resource);
    }

    if (resource === '3d') {
      if (name !== 'img') errors.push(`Slide ${slide.idx}: 3D visual ${visualIndex + 1} must be an <img>.`);
      const src = attr(tag, 'src');
      const visualId = attr(tag, 'data-visual-id');
      if (!visualId) errors.push(`Slide ${slide.idx}: 3D visual ${visualIndex + 1} missing data-visual-id.`);
      if (!/\bdata-image-slot="/.test(tag)) errors.push(`Slide ${slide.idx}: 3D visual ${visualIndex + 1} missing data-image-slot.`);
      if (!src.startsWith('images/icons/3d/')) {
        errors.push(`Slide ${slide.idx}: 3D visual ${visualIndex + 1} src must start with images/icons/3d/.`);
      } else if (!existsSync(join(deckDir, src))) {
        errors.push(`Slide ${slide.idx}: 3D visual ${visualIndex + 1} file does not exist: ${src}.`);
      }
    } else if (resource === 'lucide') {
      if (name !== 'svg') errors.push(`Slide ${slide.idx}: Lucide visual ${visualIndex + 1} must be an inline <svg>.`);
      if (!attr(tag, 'data-icon')) errors.push(`Slide ${slide.idx}: Lucide visual ${visualIndex + 1} missing data-icon.`);
      if (attr(tag, 'viewBox') !== '0 0 24 24') errors.push(`Slide ${slide.idx}: Lucide visual ${visualIndex + 1} must use viewBox="0 0 24 24".`);
    } else if (resource) {
      errors.push(`Slide ${slide.idx}: unknown data-visual-resource="${resource}".`);
    }
  });

  for (const [group, resources] of visualGroups.entries()) {
    if (resources.size > 1) {
      errors.push(`Slide ${slide.idx}: data-visual-group="${group}" mixes visual resources: ${[...resources].join(', ')}.`);
    }
  }

  const tinyPx = [...slide.html.matchAll(/font-size\s*:\s*(\d+(?:\.\d+)?)px/gi)]
    .map((m) => Number(m[1]))
    .filter((n) => n < 14);
  if (tinyPx.length) errors.push(`Slide ${slide.idx}: uses font-size below 14px (${tinyPx.join(', ')}px).`);

  const smallPx = [...slide.html.matchAll(/font-size\s*:\s*(\d+(?:\.\d+)?)px/gi)]
    .map((m) => Number(m[1]))
    .filter((n) => n >= 14 && n < 16);
  if (smallPx.length) warnings.push(`Slide ${slide.idx}: uses 14-15px text; only metadata/labels should be this small.`);

  if (/font-size\s*:\s*(10px|11px|12px|13px)|max\(\s*(10px|11px|12px|13px)/i.test(slide.html)) {
    errors.push(`Slide ${slide.idx}: contains forbidden tiny text size.`);
  }

  if (/align-items\s*:\s*end|align-self\s*:\s*end|bottom\s*:\s*(0|2vh)|margin-top\s*:\s*auto/i.test(slide.html)) {
    warnings.push(`Slide ${slide.idx}: contains bottom/end positioning; visually confirm it stays above nav safe area.`);
  }

  const text = plainText(slide.html);
  const weighted = cjkWeightedLength(text);
  if (density && allowedDensity.has(density) && weighted > textBudgetFor(density)) {
    warnings.push(`Slide ${slide.idx}: text weight ${weighted} exceeds ${density} budget ${textBudgetFor(density)}; consider higher density or split.`);
  }
  if (weighted > 900) {
    errors.push(`Slide ${slide.idx}: text weight ${weighted} is overflow; split the slide.`);
  }

  const fitItems = [...slide.html.matchAll(/<[^>]+\bdata-fit="item"[^>]*>[\s\S]*?<\/(?:article|div|li)>/gi)];
  fitItems.forEach((match, itemIndex) => {
    const itemText = plainText(match[0]);
    const len = cjkWeightedLength(itemText);
    if (len > 160) warnings.push(`Slide ${slide.idx}: data-fit item ${itemIndex + 1} is long (${len}); use main-card or split.`);
  });
});

if (warnings.length) {
  console.warn('Warnings:');
  for (const warning of warnings) console.warn(`- ${warning}`);
}

if (errors.length) {
  console.error('Enterprise deck validation failed:');
  for (const error of errors) console.error(`- ${error}`);
  process.exit(1);
}

console.log(`Enterprise deck validation passed: ${slides.length} slide(s).`);
