import unittest
import copy
from decimal import Decimal
from attribution import analyze

class TestAudit(unittest.TestCase):
    def fixture(self):return {"positions":[{"asset":"A","weight":".6","return":".1"},{"asset":"B","weight":".4","return":"-.1"}],"reported_return":".02"}
    def test_match(self):
        a=analyze(self.fixture());self.assertEqual(a["explained_return"],Decimal(".02"));self.assertTrue(a["reconciled"])
    def test_residual(self):
        d=self.fixture();d["reported_return"]=".019";a=analyze(d);self.assertEqual(a["residual_bps"],-10);self.assertFalse(a["reconciled"])
    def test_duplicate(self):
        d=self.fixture();d["positions"][1]["asset"]="A"
        with self.assertRaises(ValueError):analyze(d)
    def test_bad_weights(self):
        d=self.fixture();d["positions"][1]["weight"]=".3"
        with self.assertRaises(ValueError):analyze(d)
    def test_short(self):
        d=self.fixture();d["positions"][0]["weight"]="-1"
        with self.assertRaises(ValueError):analyze(d)
    def test_tolerance(self):
        d=self.fixture();d["reported_return"]=".019";d["tolerance"]=".001"
        self.assertTrue(analyze(d)["reconciled"])
    def test_nonfinite(self):
        d=self.fixture();d["reported_return"]="NaN"
        with self.assertRaises(ValueError):analyze(d)

if __name__ == "__main__":
    unittest.main()
