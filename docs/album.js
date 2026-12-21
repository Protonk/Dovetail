import {score} from "./score.js";

export const wrap = value => ((value % 7) + 7) % 7;
export const slot = value => 1 + wrap(value - 1);

// The listener sees only the two bass positions and the count convention.
export function read(a, b, late) {
  const code = wrap(a - b + Number(late) + 2) - 2;
  return code <= 1 ? {code, alice:code < 0, bob:Math.abs(code) === 1} : null;
}

// The performer uses certified recordings. Recover a common origin from
// the requested position in A. The bass sounds at site zero modulo seven.
export function perform(a, alice, bob, late) {
  const take = score.takes[Number(bob) - 2*Number(alice)];
  const origin = 1 - a - Number(score.reference.start);
  return slot(1 - Number(take.start) - origin + Number(late));
}

export function bars(a, b, late) {
  const answer = read(a, b, late);
  // Free placement can contradict the model. Keep the melody available.
  const second = answer ? score.takes[answer.code] : score.reference;
  return [
    {id:"a", notes:score.reference.changes, slot:a},
    {id:"b", notes:second.changes, slot:b}
  ];
}
