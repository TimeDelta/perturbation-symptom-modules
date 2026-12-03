// Renders study-sheet diagrams from their saved sources into the repository's copy of the sheet.
//
// The copy, docs/study_sheet.md with its figures in docs/study_sheet_figures/, is the one the owner reads (the owner,
// 3 December 2026: "The repository copy is always the one I mean"). For each widget id given, this reads
// docs/study_sheet_figures/sources/<widget id>.jsx (saved by experiments/extract_study_sheet_reads.py), takes the
// figure's name from configs/study_sheet_diagrams.json ("figure", under "diagrams" or "records"), renders the widget
// with React in Chromium at 760 CSS pixels and device scale 2 (so 1520 pixels wide) with light_theme.css standing in
// for the doc's theme, writes docs/study_sheet_figures/<figure>.png and records in
// docs/study_sheet_figures/rendered_from.json the SHA-256 of the source and of the PNG, which
// tests/test_study_sheet_copy_current.py checks against the stamp.
//
// Usage, from the repository root, after `npm install` in scripts/study_sheet/:
//   node scripts/study_sheet/render_figures.mjs <widget id> [<widget id> ...]
//   node scripts/study_sheet/render_figures.mjs --all
// Playwright is the copy installed with the container's browser (require('playwright') from any directory).
import { build } from 'esbuild';
import { readFileSync, writeFileSync, mkdtempSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const harnessDirectory = path.dirname(new URL(import.meta.url).pathname);
const repositoryRoot = path.resolve(harnessDirectory, '..', '..');
const registryPath = path.join(repositoryRoot, 'configs', 'study_sheet_diagrams.json');
const figuresDirectory = path.join(repositoryRoot, 'docs', 'study_sheet_figures');
const sourcesDirectory = path.join(figuresDirectory, 'sources');
const renderedFromPath = path.join(figuresDirectory, 'rendered_from.json');
const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');

const registry = JSON.parse(readFileSync(registryPath, 'utf8'));
const figureOfWidget = {};
for (const section of ['diagrams', 'records']) {
  for (const [widgetId, entry] of Object.entries(registry[section] || {})) figureOfWidget[widgetId] = entry.figure;
}
const requested = process.argv.slice(2);
const widgetIds = requested.includes('--all') ? Object.keys(figureOfWidget) : requested;
if (!widgetIds.length) { console.log('usage: node scripts/study_sheet/render_figures.mjs <widget id> ... | --all'); process.exit(2); }
const unknown = widgetIds.filter(widgetId => !figureOfWidget[widgetId]);
if (unknown.length) {
  console.log(`no "figure" in ${path.relative(repositoryRoot, registryPath)} for: ${unknown.join(' ')}; register the diagram first`);
  process.exit(2);
}

const lightThemeVariables = readFileSync(path.join(harnessDirectory, 'light_theme.css'), 'utf8');
const renderedFrom = existsSync(renderedFromPath) ? JSON.parse(readFileSync(renderedFromPath, 'utf8')) : {};
const entryDirectory = mkdtempSync(path.join(tmpdir(), 'study-sheet-entry-'));
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
const failures = [];
for (const widgetId of widgetIds) {
  const figure = figureOfWidget[widgetId];
  const sourcePath = path.join(sourcesDirectory, `${widgetId}.jsx`);
  try {
    if (!existsSync(sourcePath)) throw new Error(`no saved source at ${path.relative(repositoryRoot, sourcePath)}`);
    const entryPath = path.join(entryDirectory, `entry_${widgetId}.jsx`);
    writeFileSync(entryPath, `import React from 'react';
import { createRoot } from 'react-dom/client';
import * as shims from ${JSON.stringify(path.join(harnessDirectory, 'shims.jsx'))};
import Widget from ${JSON.stringify(sourcePath)};
window.claude = shims.claude;
createRoot(document.getElementById('root')).render(<Widget />);
`);
    const bundled = await build({ entryPoints: [entryPath], bundle: true, write: false, format: 'iife',
      jsx: 'automatic', loader: { '.jsx': 'jsx' }, nodePaths: [path.join(harnessDirectory, 'node_modules')],
      define: { 'process.env.NODE_ENV': '"production"' }, inject: [path.join(harnessDirectory, 'globals.js')] });
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${lightThemeVariables}</style></head>
<body><div id="root"></div><script>${bundled.outputFiles[0].text}</script></body></html>`;
    const pageErrors = [];
    page.removeAllListeners('pageerror');
    page.on('pageerror', error => pageErrors.push(String(error)));
    await page.setContent(html, { waitUntil: 'load' });
    await page.waitForTimeout(400);
    if (pageErrors.length) throw new Error(pageErrors.join('\n'));
    const rootElement = await page.$('#root > *');
    if (!rootElement) throw new Error('nothing rendered');
    const pngPath = path.join(figuresDirectory, `${figure}.png`);
    await rootElement.screenshot({ path: pngPath });
    renderedFrom[figure] = { widget: widgetId, source_sha256: sha256(readFileSync(sourcePath)),
      png_sha256: sha256(readFileSync(pngPath)), rendered: new Date().toISOString().slice(0, 10) };
    console.log('rendered', widgetId, '->', `${figure}.png`);
  } catch (error) {
    failures.push(widgetId); console.log('FAILED', widgetId, String(error).slice(0, 600));
  }
}
await browser.close();
const sortedRenderedFrom = Object.fromEntries(Object.entries(renderedFrom).sort(([first], [second]) => first.localeCompare(second)));
writeFileSync(renderedFromPath, JSON.stringify(sortedRenderedFrom, null, 2) + '\n');
if (failures.length) { console.log('failures:', failures.join(' ')); process.exit(1); }
