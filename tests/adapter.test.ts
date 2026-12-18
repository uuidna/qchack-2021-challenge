import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  for (const reqTool of ["algorithm", "circuit", "fault-tolerant-design"]) assert.ok(tools.some((t) => t.name === reqTool));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  const probe = await runModelProbe();
  assertProofReceipt(probe);
  assert.equal(probe.structuredContent.recovered, "110");

  for (const name of ["deutsch_jozsa", "grover", "qft", "shor", "teleportation", "simon", "phase_estimation"]) {
    const r = await callQpuTool("algorithm", { name });
    assertProofReceipt(r);
  }
  const ftd = await callQpuTool("fault-tolerant-design", { circuit: "grover", qubits: 2 });
  assertProofReceipt(ftd);

  const bell = await callQpuTool("circuit", { operations: [{ gate: "H", qubits: [{ kind: "line", x: 0 }] }, { gate: "CNOT", qubits: [{ kind: "line", x: 0 }, { kind: "line", x: 1 }] }] });
  assertProofReceipt(bell);
  assert.equal((bell.structuredContent.amplitudes as unknown[]).length, 4);

  await callQpuToolExpectError("algorithm", { name: "unknown_algo_xyz" });
});
