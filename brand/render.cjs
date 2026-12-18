// node scripts/brand/render.cjs in.svg width out.png : render an SVG to PNG with resvg (no system fonts: the logo files are outlines).
const { Resvg } = require('@resvg/resvg-js');
const fs = require('node:fs');
const [input, width, output] = process.argv.slice(2);
const svg = fs.readFileSync(input, 'utf8');
fs.writeFileSync(output, new Resvg(svg, { fitTo: { mode: 'width', value: Number(width) }, font: { loadSystemFonts: false } }).render().asPng());
