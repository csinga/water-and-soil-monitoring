import json
from pathlib import Path
import unittest

import water as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_change(self):
        r=model.analyze(self.sample)
        self.assertEqual(r["net_water_m2"],900)
        self.assertTrue(r["stable_land_mean_ndmi_change"]<0)
        self.assertEqual(r["excluded"],1)

    def test_no_data(self):
        self.assertIsNone(model.indices([0,0,0]))
        with self.assertRaises(ValueError):
            model.analyze(dict(self.sample,pixels=[]))


if __name__ == "__main__":
    unittest.main()
