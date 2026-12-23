import math
import unittest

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
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "qchack-2021-challenge")
        self.assertEqual(meta["package"], "cirq")
        self.assertIn("shor", meta["algorithms"])

    def test_grover_two_qubits_finds_marked_state(self) -> None:
        r = grover()
        self.assertEqual(r["name"], "grover")
        self.assertEqual(r["found"], r["marked"])
        self.assertAlmostEqual(r["probability"], 1.0, places=6)

    def test_grover_three_qubits_amplifies(self) -> None:
        r = grover(3)
        self.assertEqual(r["iterations"], 2)
        self.assertGreater(r["probability"], 0.9)

    def test_shor_factors_fifteen(self) -> None:
        r = shor()
        self.assertEqual(r["name"], "shor")
        self.assertEqual(r["order"], 4)
        self.assertEqual(sorted(r["factors"]), [3, 5])

    def test_shor_factors_twenty_one(self) -> None:
        r = shor(21, 2)
        self.assertEqual(r["order"], 6)
        self.assertEqual(sorted(r["factors"]), [3, 7])

    def test_teleportation_fidelity_one(self) -> None:
        r = teleportation()
        self.assertEqual(r["name"], "teleportation")
        self.assertAlmostEqual(r["fidelity"], 1.0, places=6)

    def test_deutsch_jozsa_verdicts(self) -> None:
        self.assertEqual(deutsch_jozsa()["verdict"], "balanced")
        self.assertEqual(deutsch_jozsa(3, False)["verdict"], "constant")

    def test_bernstein_vazirani_recovers_hidden(self) -> None:
        r = bernstein_vazirani()
        self.assertEqual(r["recovered"], "110")
        self.assertAlmostEqual(r["probability"], 1.0, places=6)
        self.assertEqual(bernstein_vazirani([1, 0, 1, 1])["recovered"], "1011")

    def test_simon_outcomes_orthogonal(self) -> None:
        r = simon()
        self.assertTrue(r["orthogonal"])
        self.assertEqual(r["recovered"], r["secret"])
        self.assertTrue(simon(3)["orthogonal"])

    def test_phase_estimation_exact_phase(self) -> None:
        r = phase_estimation()
        self.assertEqual(r["name"], "phase_estimation")
        self.assertEqual(r["counts"], {"010": 8})
        self.assertTrue(math.isclose(r["estimate"], 0.25))

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            grover(0)
        with self.assertRaises(ValueError):
            shor(15, 1)
        with self.assertRaises(ValueError):
            bernstein_vazirani([2])

    def test_no_network_client_remains(self) -> None:
        import importlib.util

        self.assertIsNone(importlib.util.find_spec("qchack_2021_challenge_qpu.mcp_client"))


if __name__ == "__main__":
    unittest.main()
