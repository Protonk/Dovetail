// Run with node experiments/test_web.mjs. No network, libraries or sound card.
import assert from "node:assert/strict";
import {read, perform, bars} from "../docs/album.js";
import {stroke} from "../docs/sound.js";
import {readFileSync} from "node:fs";

const html = readFileSync(new URL("../docs/index.html", import.meta.url), "utf8");
const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map(m => m[1]);
assert.equal(new Set(ids).size, ids.length, "Control and SVG IDs must be distinct");

for (const late of [false, true]) {
  let admitted = 0;
  for (let a = 1; a <= 7; ++a) {
    const possible = new Map();
    for (const alice of [false, true]) for (const bob of [false, true]) {
      // Advance the bass by ear, independently of either recorded turn.
      const b = 1 + (a - 1 + 2*alice - bob + late + 7) % 7;
      assert.equal(perform(a, alice, bob, late), b);
      assert(!possible.has(b));
      possible.set(b, {code:bob - 2*alice, alice, bob});
    }
    for (let b = 1; b <= 7; ++b) {
      const answer = read(a, b, late);
      assert.deepEqual(answer, possible.get(b) ?? null);
      if (answer) admitted++;
      assert.deepEqual(bars(a, b, late), bars(a, b, !late));
    }
  }
  assert.equal(admitted, 28);
}
assert.equal(read(6, 1, false).code, -2);
assert.equal(read(6, 1, true).code, -1);
assert.equal(read(6, 2, false), null);
assert.equal(read(6, 2, true).code, -2);

for (let bpm = 60; bpm <= 180; bpm += 10) {
  for (const note of ["down", "up", undefined]) {
    const plain = stroke(note, false, 60/bpm);
    const bass = stroke(note, true, 60/bpm);
    assert.notDeepEqual(plain, bass);
    for (const samples of [plain, bass]) {
      assert.equal(samples.length, Math.round(24000*60/bpm));
      assert(samples.every(x => Math.abs(x) <= 1));
      assert(samples.some(x => Math.abs(x) > .01));
    }
  }
}
console.log("98 readings, 13 tempos, 6 sounds per tempo. All checks passed.");
