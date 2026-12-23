"""qchack-2021-challenge adapter: algorithms simulated locally with upstream Cirq."""

from .adapter import (
    ALGORITHMS,
    REPOSITORY,
    bernstein_vazirani,
    deutsch_jozsa,
    grover,
    phase_estimation,
    quantumlib_metadata,
    shor,
    simon,
    teleportation,
)

__all__ = [
    "ALGORITHMS",
    "REPOSITORY",
    "bernstein_vazirani",
    "deutsch_jozsa",
    "grover",
    "phase_estimation",
    "quantumlib_metadata",
    "shor",
    "simon",
    "teleportation",
]
