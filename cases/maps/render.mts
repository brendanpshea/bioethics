/**
 * Draws the case-study argument maps with the argument_maps renderer.
 *
 *   cd <argument_maps clone> && npm ci
 *   npx tsx <bioethics>/cases/maps/render.mts <argument_maps clone>
 *
 * Reads cases/maps/*.argmap and writes images/argmap_<name>.png. Also prints a text
 * description of each map, to use as the start of its alt text.
 *
 * Differences from the slide version: boxes are narrower, to fit the page's text column,
 * and the "answered"/"challenged" tags are removed. Those go to whoever spoke last, and in
 * a case study they could look like a verdict.
 */
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { join, resolve } from 'node:path';

const repo = resolve(process.argv[2] ?? '.');
const here = import.meta.dirname;
const { parseArgmap } = await import(join(repo, 'src/diagram/parse.ts'));
const svgLib = await import(join(repo, 'src/diagram/svg.ts'));
const { Resvg } = createRequire(join(repo, 'package.json'))('@resvg/resvg-js');

svgLib.CLAIM_WIDTHS.splice(0, svgLib.CLAIM_WIDTHS.length, 230);

for (const file of readdirSync(here).filter((f) => f.endsWith('.argmap'))) {
  const name = file.replace('.argmap', '');
  const { diagram, errors } = parseArgmap(readFileSync(join(here, file), 'utf8'));
  if (errors.length) throw new Error(`${file}: ${errors.join('; ')}`);
  const svg: string = svgLib
    .renderDiagramSvg(diagram, { animate: false })
    .replace(/<g class="argmap-status[^>]*>.*?<\/g>/gs, '')
    // Speakers ("Tennessee:") in bold.
    .replace(/(<text [^>]*font-size="15"[^>]*>)([A-Z][^<:]{1,20}:)/g, '$1<tspan font-weight="700">$2</tspan>');
  const png = new Resvg(svg, {
    fitTo: { mode: 'zoom', value: 3 },
    background: '#ffffff',
    font: { loadSystemFonts: true, defaultFontFamily: 'DejaVu Sans' },
  }).render();
  writeFileSync(join(here, '../../images', `argmap_${name}.png`), png.asPng());
  const about = svgLib.describe(diagram).replace(/ [^.]*: (challenged|answered)\./g, '');
  console.log(`${name} (${svg.match(/viewBox="0 0 ([^"]*)"/)![1]})\n  ${about}`);
}
