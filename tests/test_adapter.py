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


if __name__ == "__main__":
    unittest.main()
