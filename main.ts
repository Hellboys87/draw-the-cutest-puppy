// Draw the Cutest Puppy - entrypoint.
// The puppy image is drawn with code by draw_puppy.py (Pillow) and shipped
// as entry.png in this repository. This program only copies that image to
// the grader's output directory. Node stdlib only, no network, no fonts.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
// The grader runs this in a slim sandbox, so check the shipped image is
// actually beside this entrypoint before copying: a clear error naming
// the expected path beats a raw copy stack trace if it is ever missing.
if (!existsSync(source)) {
  console.error(`error: expected shipped image not found at ${source}`);
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
