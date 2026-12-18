import unittest
from qchack_2021_challenge_qpu.mcp_client import call_tool
from qchack_2021_challenge_qpu import (
    bernstein_vazirani,
    deutsch_jozsa,
    grover,
    phase_estimation,
    quantumlib_metadata,
    shor,
    simon,
    teleportation,
)


class QcHack2021AdapterTests(unittest.TestCase):
    def test_hackathon_algorithms(self) -> None:
        repo = quantumlib_metadata()["structuredContent"]["repositories"][0]
        self.assertEqual(repo["name"], "qchack-2021-challenge")
        self.assertTrue(repo["sealed"])
        self.assertEqual(grover()["structuredContent"]["name"], "grover")
        self.assertEqual(shor()["structuredContent"]["name"], "shor")
        self.assertTrue(teleportation()["structuredContent"]["physics"])
        self.assertEqual(deutsch_jozsa()["structuredContent"]["verdict"], "balanced")
        self.assertEqual(bernstein_vazirani()["structuredContent"]["recovered"], "110")
        self.assertTrue(simon()["structuredContent"]["orthogonal"])
        self.assertEqual(phase_estimation()["structuredContent"]["name"], "phase_estimation")


    def test_full_use_cases(self) -> None:
        from qchack_2021_challenge_qpu.mcp_client import assert_proof_receipt
        assert_proof_receipt(grover())
        assert_proof_receipt(call_tool("fault-tolerant-design", {"circuit": "grover", "qubits": 2}))
        with self.assertRaises(RuntimeError):
            call_tool("algorithm", {"name": "unknown_algo_xyz"})


if __name__ == "__main__":
    unittest.main()
