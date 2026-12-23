"""qchack-2021-challenge algorithms simulated locally with the upstream cirq package."""

from __future__ import annotations

import math
from fractions import Fraction
from importlib.metadata import version
from typing import Any

import cirq
import numpy as np

REPOSITORY = "qchack-2021-challenge"
UPSTREAM = "https://github.com/quantumlib/qchack-2021-challenge"
ALGORITHMS = (
    "grover",
    "shor",
    "teleportation",
    "deutsch_jozsa",
    "bernstein_vazirani",
    "simon",
    "phase_estimation",
)
MAX_QUBITS = 18


def _width(qubits: int, total: int) -> None:
    if qubits < 1:
        raise ValueError(f"qubits must be at least 1, got {qubits}")
    if total > MAX_QUBITS:
        raise ValueError(f"needs {total} simulated qubits, more than {MAX_QUBITS}")


def _marginal(circuit: cirq.Circuit, order: list[cirq.Qid], keep: list[cirq.Qid]) -> np.ndarray:
    state = cirq.Simulator(dtype=np.complex128).simulate(circuit, qubit_order=order).final_state_vector
    probs = (np.abs(state) ** 2).reshape((2,) * len(order))
    drop = tuple(i for i, q in enumerate(order) if q not in keep)
    return probs.sum(axis=drop).reshape(-1) if drop else probs.reshape(-1)


def _bits(index: int, width: int) -> str:
    return format(index, f"0{width}b")


def _base(name: str) -> dict[str, Any]:
    return {"repository": REPOSITORY, "name": name, "cirq": version("cirq-core")}


def grover(qubits: int = 2) -> dict[str, Any]:
    _width(qubits, qubits)
    q = cirq.LineQubit.range(qubits)
    mcz = cirq.Z(q[-1]).controlled_by(*q[:-1]) if qubits > 1 else cirq.Z(q[0])
    iterations = max(1, math.floor(math.pi / 4 * math.sqrt(2**qubits)))
    circuit = cirq.Circuit(cirq.H.on_each(*q))
    for _ in range(iterations):
        circuit += mcz
        circuit += [cirq.H.on_each(*q), cirq.X.on_each(*q), mcz, cirq.X.on_each(*q), cirq.H.on_each(*q)]
    probs = _marginal(circuit, q, q)
    marked = "1" * qubits
    return {
        **_base("grover"),
        "qubits": qubits,
        "marked": marked,
        "iterations": iterations,
        "found": _bits(int(np.argmax(probs)), qubits),
        "probability": float(probs[-1]),
    }


def _modmul_matrix(multiplier: int, n: int, width: int) -> np.ndarray:
    dim = 2**width
    m = np.zeros((dim, dim))
    for y in range(dim):
        m[(multiplier * y) % n if y < n else y, y] = 1
    return m


def shor(n: int = 15, a: int = 7) -> dict[str, Any]:
    if n < 3:
        raise ValueError(f"N must be at least 3, got {n}")
    if not 2 <= a < n:
        raise ValueError(f"a must satisfy 2 <= a < N, got {a}")
    if math.gcd(a, n) != 1:
        raise ValueError(f"a={a} shares the factor {math.gcd(a, n)} with N={n}")
    width = n.bit_length()
    counting = 2 * width
    _width(width, counting + width)
    c = cirq.LineQubit.range(counting)
    w = cirq.LineQubit.range(counting, counting + width)
    circuit = cirq.Circuit(cirq.X(w[-1]), cirq.H.on_each(*c))
    for j, control in enumerate(c):
        gate = cirq.MatrixGate(_modmul_matrix(pow(a, 2 ** (counting - 1 - j), n), n, width))
        circuit.append(gate.on(*w).controlled_by(control))
    circuit.append(cirq.qft(*c, inverse=True))
    probs = _marginal(circuit, c + w, c)
    order = None
    peaks = []
    for index in np.argsort(-probs):
        if probs[index] < 1e-9:
            break
        r = Fraction(int(index), 2**counting).limit_denominator(n).denominator
        peaks.append({"measured": int(index), "probability": float(probs[index]), "denominator": r})
        for k in range(1, n // r + 1):
            if pow(a, k * r, n) == 1:
                order = k * r if order is None else min(order, k * r)
                break
    factors: list[int] = []
    if order is not None and order % 2 == 0 and pow(a, order // 2, n) != n - 1:
        half = pow(a, order // 2, n)
        factors = sorted({math.gcd(half - 1, n), math.gcd(half + 1, n)} - {1, n})
    return {**_base("shor"), "N": n, "a": a, "counting": counting, "order": order, "factors": factors, "peaks": peaks}


def teleportation() -> dict[str, Any]:
    m, alice, bob = cirq.LineQubit.range(3)
    prepare = cirq.Circuit(cirq.H(m), cirq.T(m))
    circuit = prepare + cirq.Circuit(
        cirq.H(alice),
        cirq.CNOT(alice, bob),
        cirq.CNOT(m, alice),
        cirq.H(m),
        cirq.CNOT(alice, bob),
        cirq.CZ(m, bob),
    )
    psi = cirq.final_state_vector(prepare, qubit_order=[m], dtype=np.complex128)
    rho = cirq.DensityMatrixSimulator(dtype=np.complex128).simulate(circuit, qubit_order=[m, alice, bob]).final_density_matrix
    rho_bob = cirq.partial_trace(rho.reshape((2,) * 6), keep_indices=[2])
    fidelity = float(np.real(np.conj(psi) @ rho_bob @ psi))
    bloch = lambda r: [float(np.real(np.trace(r @ p))) for p in (cirq.unitary(cirq.X), cirq.unitary(cirq.Y), cirq.unitary(cirq.Z))]
    return {
        **_base("teleportation"),
        "prepared": "T·H|0>",
        "fidelity": fidelity,
        "messageBloch": bloch(np.outer(psi, np.conj(psi))),
        "bobBloch": bloch(rho_bob),
    }


def deutsch_jozsa(qubits: int = 3, balanced: bool = True) -> dict[str, Any]:
    _width(qubits, qubits + 1)
    x = cirq.LineQubit.range(qubits)
    y = cirq.LineQubit(qubits)
    circuit = cirq.Circuit(cirq.X(y), cirq.H.on_each(*x, y))
    if balanced:
        circuit += [cirq.CNOT(q, y) for q in x]
    circuit += cirq.H.on_each(*x)
    zero = float(_marginal(circuit, x + [y], x)[0])
    return {
        **_base("deutsch_jozsa"),
        "qubits": qubits,
        "oracle": "parity" if balanced else "zero",
        "probabilityZero": zero,
        "verdict": "constant" if zero > 0.5 else "balanced",
    }


def bernstein_vazirani(hidden: list[int] | None = None) -> dict[str, Any]:
    hidden = [1, 1, 0] if hidden is None else list(hidden)
    if not hidden or any(b not in (0, 1) for b in hidden):
        raise ValueError(f"hidden must be a non-empty list of 0 and 1, got {hidden}")
    n = len(hidden)
    _width(n, n + 1)
    x = cirq.LineQubit.range(n)
    y = cirq.LineQubit(n)
    circuit = cirq.Circuit(cirq.X(y), cirq.H.on_each(*x, y))
    circuit += [cirq.CNOT(q, y) for q, b in zip(x, hidden) if b]
    circuit += cirq.H.on_each(*x)
    probs = _marginal(circuit, x + [y], x)
    best = int(np.argmax(probs))
    return {
        **_base("bernstein_vazirani"),
        "hidden": hidden,
        "recovered": _bits(best, n),
        "probability": float(probs[best]),
    }


def simon(qubits: int = 2) -> dict[str, Any]:
    _width(qubits, 2 * qubits)
    secret = "1" * qubits
    x = cirq.LineQubit.range(qubits)
    y = cirq.LineQubit.range(qubits, 2 * qubits)
    circuit = cirq.Circuit(cirq.H.on_each(*x))
    circuit += [cirq.CNOT(a, b) for a, b in zip(x, y)]
    pivot = secret.index("1")
    circuit += [cirq.CNOT(x[pivot], y[i]) for i, s in enumerate(secret) if s == "1"]
    circuit += cirq.H.on_each(*x)
    probs = _marginal(circuit, x + y, x)
    outcomes = [i for i, p in enumerate(probs) if p > 1e-9]
    s = int(secret, 2)
    dot = lambda u, v: bin(u & v).count("1") % 2
    candidates = [c for c in range(1, 2**qubits) if all(dot(o, c) == 0 for o in outcomes)]
    return {
        **_base("simon"),
        "qubits": qubits,
        "secret": secret,
        "outcomes": [{"y": _bits(o, qubits), "probability": float(probs[o])} for o in outcomes],
        "orthogonal": all(dot(o, s) == 0 for o in outcomes),
        "recovered": _bits(candidates[0], qubits) if len(candidates) == 1 else None,
    }


def phase_estimation(theta: float = 0.25, bits: int = 3, repetitions: int = 8) -> dict[str, Any]:
    if bits < 1:
        raise ValueError(f"bits must be at least 1, got {bits}")
    if repetitions < 1:
        raise ValueError(f"repetitions must be at least 1, got {repetitions}")
    _width(bits, bits + 1)
    c = cirq.LineQubit.range(bits)
    target = cirq.LineQubit(bits)
    circuit = cirq.Circuit(cirq.X(target), cirq.H.on_each(*c))
    for j, control in enumerate(c):
        circuit.append(cirq.ZPowGate(exponent=2 * theta * 2 ** (bits - 1 - j)).on(target).controlled_by(control))
    circuit.append(cirq.qft(*c, inverse=True))
    circuit.append(cirq.measure(*c, key="phase"))
    histogram = cirq.Simulator(dtype=np.complex128).run(circuit, repetitions=repetitions).histogram(key="phase")
    counts = {_bits(k, bits): int(v) for k, v in sorted(histogram.items())}
    best = max(histogram.items(), key=lambda kv: kv[1])[0]
    return {
        **_base("phase_estimation"),
        "theta": theta,
        "bits": bits,
        "repetitions": repetitions,
        "counts": counts,
        "estimate": best / 2**bits,
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "cirq",
        "version": version("cirq"),
        "algorithms": list(ALGORITHMS),
    }
