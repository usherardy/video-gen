// node build.mjs -> index.html (timeline.json inlined so the page runs from file://; assets stay as files)
import fs from 'node:fs';
import path from 'node:path';
const dir = path.dirname(new URL(import.meta.url).pathname);
const tl = JSON.parse(fs.readFileSync(path.join(dir, 'timeline.json'), 'utf8'));
const html = fs.readFileSync(path.join(dir, 'index.src.html'), 'utf8').replace('/*TIMELINE_JSON*/null', JSON.stringify(tl));
fs.writeFileSync(path.join(dir, 'index.html'), html);
console.log('index.html built,', tl.duration, 's');
