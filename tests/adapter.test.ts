import test from "node:test";
import assert from "node:assert/strict";
import {
  bernsteinVazirani,
  deutschJozsa,
  grover,
  phaseEstimation,
  quantumlibMetadata,
  REPOSITORY,
  shor,
  simon,
  teleportation,
} from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter computes locally through upstream Cirq`, () => {
  assert.equal(quantumlibMetadata().package, "cirq");
  assert.equal(bernsteinVazirani([1, 1, 0]).recovered, "110");
  assert.equal(deutschJozsa(3, true).verdict, "balanced");
  assert.equal(grover(2).found, grover(2).marked);
  assert.deepEqual([...shor(15, 7).factors].sort((a, b) => a - b), [3, 5]);
  assert.ok(Math.abs(teleportation().fidelity - 1) < 1e-6);
  assert.equal(simon(2).orthogonal, true);
  assert.equal(phaseEstimation(0.25, 3, 8).estimate, 0.25);
  assert.throws(() => grover(0), /at least 1/);
});
