// GoBull.ai waitlist quote entry.
// Copies POST.json (the address of the quote post on X) from the entry
// directory to the output directory, byte for byte. Node standard
// library only; no network, no randomness, same bytes every run.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const botDir = process.env.MAKEFUN_BOT_DIR
  ? resolve(process.env.MAKEFUN_BOT_DIR)
  : here;
const outputDir = process.env.MAKEFUN_OUTPUT_DIR
  ? resolve(process.env.MAKEFUN_OUTPUT_DIR)
  : "/output";

// Prefer POST.json in the directory the kit points at; fall back to the
// directory this script lives in (the repository root).
const candidates = [join(botDir, "POST.json"), join(here, "POST.json")];
const source = candidates.find((path) => existsSync(path));

if (!source) {
  console.error(
    `error: POST.json not found (looked in ${candidates.join(" and ")})`,
  );
  process.exit(1);
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(source, join(outputDir, "POST.json"));
console.log(`copied POST.json from ${source} to ${outputDir}`);
