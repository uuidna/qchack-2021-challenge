import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export const REPOSITORY = "qchack-2021-challenge";

const SRC = fileURLToPath(new URL(".", import.meta.url));

interface Base {
  repository: string;
  name: string;
  cirq: string;
}

export interface Grover extends Base {
  qubits: number;
  marked: string;
  iterations: number;
  found: string;
  probability: number;
}

export interface Shor extends Base {
  N: number;
  a: number;
  counting: number;
  order: number | null;
  factors: number[];
  peaks: Array<{ measured: number; probability: number; denominator: number }>;
}

export interface Teleportation extends Base {
  prepared: string;
  fidelity: number;
  messageBloch: number[];
  bobBloch: number[];
}

export interface DeutschJozsa extends Base {
  qubits: number;
  oracle: string;
  probabilityZero: number;
  verdict: "constant" | "balanced";
}

export interface BernsteinVazirani extends Base {
  hidden: number[];
  recovered: string;
  probability: number;
}

export interface Simon extends Base {
  qubits: number;
  secret: string;
  outcomes: Array<{ y: string; probability: number }>;
  orthogonal: boolean;
  recovered: string | null;
}

export interface PhaseEstimation extends Base {
  theta: number;
  bits: number;
  repetitions: number;
  counts: Record<string, number>;
  estimate: number;
}

export interface QuantumlibMetadata {
  repository: string;
  upstream: string;
  package: string;
  version: string;
  algorithms: string[];
}

function runPython<T>(args: unknown[]): T {
  const python = process.env.PYTHON ?? "python3";
  const [command, ...rest] = args;
  const run = spawnSync(python, ["-m", "qchack_2021_challenge_qpu", String(command), ...rest.map((a) => JSON.stringify(a))], {
    encoding: "utf8",
    env: { ...process.env, PYTHONPATH: [SRC, process.env.PYTHONPATH].filter(Boolean).join(":") },
  });
  if (run.error) throw run.error;
  const out = JSON.parse(run.stdout || "{}");
  if (run.status !== 0) throw new Error(out.error ?? run.stderr);
  return out as T;
}

export function quantumlibMetadata(): QuantumlibMetadata {
  return runPython<QuantumlibMetadata>(["metadata"]);
}

export function grover(qubits = 2): Grover {
  return runPython<Grover>(["grover", qubits]);
}

export function shor(n = 15, a = 7): Shor {
  return runPython<Shor>(["shor", n, a]);
}

export function teleportation(): Teleportation {
  return runPython<Teleportation>(["teleportation"]);
}

export function deutschJozsa(qubits = 3, balanced = true): DeutschJozsa {
  return runPython<DeutschJozsa>(["deutsch_jozsa", qubits, balanced]);
}

export function bernsteinVazirani(hidden: number[] = [1, 1, 0]): BernsteinVazirani {
  return runPython<BernsteinVazirani>(["bernstein_vazirani", hidden]);
}

export function simon(qubits = 2): Simon {
  return runPython<Simon>(["simon", qubits]);
}

export function phaseEstimation(theta = 0.25, bits = 3, repetitions = 8): PhaseEstimation {
  return runPython<PhaseEstimation>(["phase_estimation", theta, bits, repetitions]);
}
