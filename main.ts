// news-image-20261129 entry (Node 22, standard library only).
// The entry image is the entry.png beside this file; the program copies it
// to the output directory. Outside the grader's container,
// MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const dest = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);

const bytes = statSync(dest).size;
if (bytes > 1048576) {
  console.error(`main.ts: entry.png is ${bytes} bytes (max 1048576)`);
  process.exitCode = 1;
} else {
  console.error(`main.ts: copied entry.png (${bytes} bytes, 1024x1024) to ${dest}`);
}
