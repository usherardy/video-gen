// node build.mjs -> index.html (timeline.json and the asset lists inlined so the page runs from file://)
import fs from 'node:fs';
import path from 'node:path';
const dir = path.dirname(new URL(import.meta.url).pathname);
const tl = JSON.parse(fs.readFileSync(path.join(dir, 'timeline.json'), 'utf8'));
const ls = d => fs.readdirSync(path.join(dir, 'assets', d)).filter(f => /\.(jpe?g|webp|png)$/i.test(f)).sort();
const assets = { brands: ls('brands'), site: ls('site'), lookbook: ls('lookbook'), rec: ls('rec'),
  feedFrames: fs.readdirSync(path.join(dir, 'assets/rec/frames/feed')).length, mallFrames: fs.readdirSync(path.join(dir, 'assets/rec/frames/mall')).length };
const html = fs.readFileSync(path.join(dir, 'index.src.html'), 'utf8')
  .replace('/*TIMELINE_JSON*/null', JSON.stringify(tl)).replace('/*ASSETS_JSON*/null', JSON.stringify(assets));
fs.writeFileSync(path.join(dir, 'index.html'), html);
console.log('index.html built,', tl.duration, 's');
