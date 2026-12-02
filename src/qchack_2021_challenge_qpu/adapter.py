"""qchack-2021-challenge adapter backed by https://qpu.uuidna.com/api/mcp."""

from __future__ import annotations

from typing import Any
from .mcp_client import call_tool

REPOSITORY = "qchack-2021-challenge"


def quantumlib_metadata(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("quantumlib", {"repository": REPOSITORY, "documentation": True}, endpoint=endpoint)


def grover(qubits: int = 2, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "grover", "qubits": qubits}, endpoint=endpoint)


def shor(n: int = 15, a: int = 7, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "shor", "N": n, "a": a}, endpoint=endpoint)


def teleportation(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "teleportation"}, endpoint=endpoint)


def deutsch_jozsa(qubits: int = 3, balanced: bool = True, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "deutsch_jozsa", "qubits": qubits, "balanced": balanced}, endpoint=endpoint)


def bernstein_vazirani(hidden: list[int] | None = None, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "bernstein_vazirani", "hidden": hidden or [1, 1, 0]}, endpoint=endpoint)


def simon(qubits: int = 2, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "simon", "qubits": qubits}, endpoint=endpoint)


def phase_estimation(theta: float = 0.25, bits: int = 3, repetitions: int = 8, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "phase_estimation", "theta": theta, "bits": bits, "repetitions": repetitions}, endpoint=endpoint)
