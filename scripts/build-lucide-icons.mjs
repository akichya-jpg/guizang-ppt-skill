#!/usr/bin/env node
import { mkdir, writeFile } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import https from 'node:https';

const __dirname = dirname(fileURLToPath(import.meta.url));
const root = join(__dirname, '..');
const outFile = join(root, 'assets', 'lucide-icons.json');
const version = process.env.LUCIDE_STATIC_VERSION || '0.541.0';
const baseUrl = `https://unpkg.com/lucide-static@${version}/icons`;

const iconSpecs = [
  ['target'],
  ['check'],
  ['circle-check'],
  ['x'],
  ['circle-x'],
  ['triangle-alert', 'alert-triangle'],
  ['info'],
  ['arrow-right'],
  ['arrow-down'],
  ['chevron-right'],
  ['list-checks', 'list-check'],
  ['workflow'],
  ['brain'],
  ['sparkles'],
  ['file-text'],
  ['book-open'],
  ['users'],
  ['user-check'],
  ['settings'],
  ['shield-check'],
  ['shield-alert'],
  ['chart-bar', 'bar-chart-3', 'bar-chart'],
  ['chart-line', 'line-chart'],
  ['trending-up'],
  ['timer'],
  ['pen-line', 'edit-3'],
  ['search'],
  ['filter'],
  ['download'],
  ['upload'],
  ['image'],
  ['presentation'],
  ['layers'],
  ['boxes'],
  ['network'],
  ['database'],
  ['server'],
  ['cloud'],
  ['lock'],
  ['lightbulb'],
  ['flag'],
  ['route'],
  ['gauge'],
  ['trophy'],
];

function fetchText(url, redirects = 0) {
  return new Promise((resolve, reject) => {
    https.get(url, (res) => {
      if ([301, 302, 303, 307, 308].includes(res.statusCode) && res.headers.location && redirects < 4) {
        const nextUrl = new URL(res.headers.location, url).toString();
        res.resume();
        fetchText(nextUrl, redirects + 1).then(resolve, reject);
        return;
      }
      let body = '';
      res.setEncoding('utf8');
      res.on('data', chunk => { body += chunk; });
      res.on('end', () => {
        if (res.statusCode !== 200) {
          reject(new Error(`HTTP ${res.statusCode} for ${url}`));
          return;
        }
        resolve(body);
      });
    }).on('error', reject);
  });
}

function normalizeSvg(rawSvg, name) {
  const viewBox = rawSvg.match(/\bviewBox="([^"]+)"/)?.[1] || '0 0 24 24';
  const body = rawSvg
    .replace(/^[\s\S]*?<svg\b[^>]*>/i, '')
    .replace(/<\/svg>\s*$/i, '')
    .trim();
  if (!body || !/stroke="currentColor"/.test(rawSvg)) {
    throw new Error(`Unexpected Lucide SVG for ${name}`);
  }
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="${viewBox}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${body}</svg>`;
  return { viewBox, body, svg };
}

async function fetchIcon(candidates) {
  const errors = [];
  for (const candidate of candidates) {
    const url = `${baseUrl}/${candidate}.svg`;
    try {
      const raw = await fetchText(url);
      return { sourceName: candidate, ...normalizeSvg(raw, candidate) };
    } catch (error) {
      errors.push(`${candidate}: ${error.message}`);
    }
  }
  throw new Error(errors.join('; '));
}

const icons = {};
const failures = [];

for (const candidates of iconSpecs) {
  const canonical = candidates[0];
  try {
    icons[canonical] = await fetchIcon(candidates);
  } catch (error) {
    failures.push(`${canonical}: ${error.message}`);
  }
}

if (failures.length) {
  console.error('Failed to build Lucide icons:');
  for (const failure of failures) console.error(`- ${failure}`);
  process.exit(1);
}

const payload = {
  version: 1,
  library: 'lucide',
  source: `lucide-static@${version}`,
  generatedBy: 'scripts/build-lucide-icons.mjs',
  usage: 'Inline SVG only. Do not use Lucide CDN or <i data-lucide> placeholders in generated decks.',
  icons,
};

await mkdir(dirname(outFile), { recursive: true });
await writeFile(outFile, `${JSON.stringify(payload, null, 2)}\n`, 'utf8');
console.log(`Wrote ${Object.keys(icons).length} Lucide icons to ${outFile}`);
