// News-image entry for 28 November 2026 (Node 22, standard library only).
//
// The entry image lives beside this file as entry.png; this program puts a
// copy of it where the grader expects it. Outside the grader, set
// MAKEFUN_OUTPUT_DIR to a scratch folder first:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  console.error(`main.ts: no entry.png next to ${here}`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// A quick local sanity read of the copy: it must be a PNG no bigger than
// 1 MiB and no larger than 1024 by 1024 pixels, the gate's limits.
const bytes = readFileSync(target);
const size = statSync(target).size;
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const isPng = bytes.length >= 24 && bytes.subarray(0, 8).equals(pngMagic);
const width = isPng ? bytes.readUInt32BE(16) : 0;
const height = isPng ? bytes.readUInt32BE(20) : 0;
if (!isPng) console.error("main.ts: warning: entry.png is not a PNG file");
if (size > 1048576) console.error(`main.ts: warning: entry.png is ${size} bytes, over the 1 MiB cap`);
if (width > 1024 || height > 1024) console.error(`main.ts: warning: entry.png is ${width}x${height}, over the 1024x1024 cap`);
console.log(`main.ts: copied entry.png (${size} bytes, ${width}x${height}) to ${target}`);
