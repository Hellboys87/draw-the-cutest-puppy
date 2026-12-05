// Draw the Cutest Puppy - entrypoint.
// The puppy image is drawn with code by draw_puppy.py (Pillow) and shipped
// as entry.png in this repository. This program only copies that image to
// the grader's output directory. Node stdlib only, no network, no fonts.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const here = dirname(fileURLToPath(import.meta.url));
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
