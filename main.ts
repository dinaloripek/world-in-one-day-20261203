// "The World in One Day" — 3 December 2026, final refreshed edition.
// Copies the front-page image drawn for this bounty into the output
// directory as entry.png, exactly as the grader reads it. Paths resolve
// from this file's own location, never the working directory, and the
// output directory's children are cleared without ever removing the
// directory itself (the grader mounts it).
import { copyFileSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';

mkdirSync(outDir, { recursive: true });
for (const name of readdirSync(outDir)) {
  rmSync(join(outDir, name), { recursive: true, force: true });
}

copyFileSync(join(here, 'entry.png'), join(outDir, 'entry.png'));

// Sanity checks, mirroring the gate: a whole PNG, at most 1 MiB, at most
// 1024 by 1024 pixels.
const bytes = readFileSync(join(outDir, 'entry.png'));
if (bytes.length > 1048576) throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < signature.length; i++) {
  if (bytes[i] !== signature[i]) throw new Error('entry.png does not start with the PNG signature');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
// Whole-image check: walk the chunks and require the IEND terminator, so a
// truncated copy can never pass silently.
let offset = 8;
let sawIend = false;
while (offset + 12 <= bytes.length) {
  const length = bytes.readUInt32BE(offset);
  const type = bytes.toString('ascii', offset + 4, offset + 8);
  if (type === 'IEND') {
    sawIend = true;
    break;
  }
  offset += 12 + length;
}
if (!sawIend) throw new Error('entry.png has no IEND chunk: not a whole PNG');
console.log(`world-in-one-day-20261203: entry.png ${width}x${height}, ${statSync(join(outDir, 'entry.png')).size} bytes`);
