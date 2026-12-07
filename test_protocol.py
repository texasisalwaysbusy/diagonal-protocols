import json
import unittest
from fractions import Fraction as F
from pathlib import Path
from protocol import evaluate


class ProtocolTests(unittest.TestCase):
    def test_adaptive_example(self):
        data = json.loads(Path(__file__).with_name("example.json").read_text())
        result = evaluate(**data)
        leaves = result["leaves"]
        self.assertEqual([leaf["probability"] for leaf in leaves],
                         [F(9, 50), F(8, 25), F(1, 2)])
        self.assertEqual(result["mean_measurements"], F(3, 2))
        self.assertEqual(leaves[-1]["amplitudes"]["11"], F(-3, 5))

    def test_incomplete_measurement(self):
        with self.assertRaises(ValueError):
            evaluate({"0": 1}, {"qubit": 0, "outcomes": {
                "keep": {"diagonal": [1, 0], "next": None}}})

    def test_qubit_order(self):
        outcomes = {str(i): {"diagonal": [1-i, i], "next": None} for i in (0, 1)}
        result = evaluate({"01": 3}, {"qubit": 1, "outcomes": outcomes})
        self.assertEqual(result["leaves"][0]["path"], ["1"])
        self.assertEqual(result["mean_measurements"], 1)
