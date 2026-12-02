"""qchack-2021-challenge adapter for https://qpu.uuidna.com/api/mcp."""

from .mcp_client import DEFAULT_ENDPOINT, call_tool
from .adapter import REPOSITORY, bernstein_vazirani, deutsch_jozsa, grover, phase_estimation, quantumlib_metadata, shor, simon, teleportation

__all__ = ["DEFAULT_ENDPOINT", "REPOSITORY", "call_tool", "bernstein_vazirani", "deutsch_jozsa", "grover", "phase_estimation", "quantumlib_metadata", "shor", "simon", "teleportation"]
