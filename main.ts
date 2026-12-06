// News-image entry for make.fun's "Sum up 6 December's world news in one
// image" bounty (Node 22, standard library only).
//
// The entry image is entry.png beside this file: a broadsheet front page
// drawn by draw.py (kept in the repo as the image's source). This program
// copies it to /output/entry.png, then checks the gate's limits itself
// (PNG/JPEG, at most 1 MiB, at most 1024x1024) and names any breach on
// stderr so a local run shows it before submission.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const here = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(here, join(outDir, 'entry.png'));

const bytes = statSync(here).size;
const head = readFileSync(here).subarray(0, 32);
const isPng =
  head.length >= 24 &&
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47 &&
  head.toString('ascii', 12, 16) === 'IHDR';
if (!isPng) {
  console.error('main.ts: entry.png is not a PNG the gate can read');
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (bytes > 1048576) console.error(`main.ts: entry.png is ${bytes} bytes (max 1048576)`);
  if (width > 1024 || height > 1024) console.error(`main.ts: entry.png is ${width}x${height} pixels (max 1024x1024)`);
}
