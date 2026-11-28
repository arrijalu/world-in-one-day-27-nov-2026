// World in One Day entrypoint: verify the adjacent 1024x1024 entry.png and
// publish its exact bytes to MAKEFUN_OUTPUT_DIR (default /output).
// Node 22, standard library only.

import { createHash } from 'node:crypto';
import {
  chmodSync,
  mkdirSync,
  readFileSync,
  renameSync,
  unlinkSync,
  writeFileSync,
} from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const PNG_SIGNATURE = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
const MAX_BYTES = 1048576;

function fail(message: string): never {
  console.error('main.ts: ' + message);
  process.exit(1);
}

function describe(error: unknown): string {
  return error instanceof Error ? error.message : String(error);
}

const source = fileURLToPath(new URL('./entry.png', import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

let png: Buffer;
try {
  png = readFileSync(source);
} catch (error) {
  fail('cannot read ' + source + ': ' + describe(error));
}

if (!png.subarray(0, 8).equals(PNG_SIGNATURE)) {
  fail(source + ' is not a PNG (bad signature)');
}
if (png.length > MAX_BYTES) {
  fail(source + ' is ' + png.length + ' bytes, over ' + MAX_BYTES);
}
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  fail(source + ' is ' + width + 'x' + height + ', not 1024x1024');
}

try {
  mkdirSync(outDir, { recursive: true });
} catch (error) {
  fail('cannot create output directory ' + outDir + ': ' + describe(error));
}

const temp = join(outDir, '.entry.png.' + process.pid + '.' + Date.now() + '.tmp');
try {
  writeFileSync(temp, png);
  chmodSync(temp, 0o644);
  renameSync(temp, target);
} catch (error) {
  try {
    unlinkSync(temp);
  } catch {
    // the rename may already have consumed the temp file
  }
  fail('cannot publish ' + target + ': ' + describe(error));
}

const sha256 = createHash('sha256').update(png).digest('hex');
console.log('published ' + target);
console.log('entry.png: ' + png.length + ' bytes, 1024x1024, sha256 ' + sha256);
