// Operation Leftovers -- entry writer for "One Image: The Fridge at 3 A.M."
//
// Copies the prebuilt entry.png sitting next to this file into the output
// directory the grader reads: $MAKEFUN_OUTPUT_DIR when set, otherwise
// /output. Node standard library only; no dependencies, no network.

import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024;

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

if (!existsSync(source)) {
  console.error(`entry.png not found next to main.ts (looked in ${here})`);
  process.exit(1);
}

const size = statSync(source).size;
if (size === 0) {
  console.error("entry.png is empty; rebuild it with build_entry.py");
  process.exit(1);
}
if (size > MAX_BYTES) {
  console.error(`entry.png is ${size} bytes, over the 1 MiB limit`);
  process.exit(1);
}

// The grader mounts a fresh output directory; locally MAKEFUN_OUTPUT_DIR
// points at a scratch folder so the same code path can be exercised.
const outputDir = process.env.MAKEFUN_OUTPUT_DIR?.trim() || "/output";
mkdirSync(outputDir, { recursive: true });

const destination = join(outputDir, "entry.png");
copyFileSync(source, destination);

// Verify the copy landed intact before claiming success.
const written = statSync(destination).size;
if (written !== size) {
  console.error(`copy truncated: wrote ${written} of ${size} bytes`);
  process.exit(1);
}

console.log(`wrote ${destination} (${written} bytes)`);
