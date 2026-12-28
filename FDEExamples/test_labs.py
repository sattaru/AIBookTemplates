# Author: Praveen Sattaru
import json
import unittest
from unittest.mock import patch

import lab


class RecipeTests(unittest.TestCase):
    def test_coverage(self):
        self.assertEqual(set(lab.CASES), set(range(1, 51)))
        for n, (fn, rows) in lab.CASES.items():
            self.assertGreaterEqual(len(rows), 3, n)
            self.assertEqual(len(set(r[0] for r in rows)), len(rows))
            self.assertTrue(lab.title(n))

    def test_input_must_be_an_object(self):
        with self.assertRaises(ValueError):
            lab.evaluate(25, [])

    def test_cost_transfer(self):
        baseline = dict(saved_minutes=45, hourly_rate=40, review_minutes=20,
                        review_rate=60, repair_minutes=15, repair_rate=40,
                        fees=2, accepted=10)
        result = lab.economics(**baseline)
        self.assertEqual(result["net_staff_minutes"], 10)
        self.assertEqual(result["net_value"], -2)
        self.assertEqual(result["roi_percent"], -6.25)
        for key, bad in [("accepted", 0), ("fees", -1), ("review_rate", float("nan"))]:
            with self.assertRaises(ValueError):
                lab.economics(**{**baseline, key: bad})
        self.assertIsNone(lab.economics(1, 1, 0, 0, 0, 0, 0, 1)["roi_percent"])

    @patch("lab.http.client.HTTPConnection")
    def test_optional_commentary(self, connect):
        client = connect.return_value
        reply = client.getresponse.return_value
        reply.status = 200
        reply.read.return_value = b'{"response":"Check store context."}'
        self.assertEqual(lab.explain("local", 25, {"aisle": 7}), "Check store context.")
        connect.assert_called_with("127.0.0.1", 11434, timeout=60)
        self.assertEqual(client.request.call_args.args[:2], ("POST", "/api/generate"))
        self.assertFalse(json.loads(client.request.call_args.args[2])["stream"])
        reply.status = 404
        with self.assertRaises(ValueError):
            lab.explain("local", 25, {})
        client.close.assert_called()
        with self.assertRaises(ValueError):
            lab.explain("model:cloud", 25, {})


def scenario(n, label, data, expected):
    def test(self):
        inputs = json.loads(json.dumps(data, allow_nan=False))
        actual = lab.evaluate(n, inputs)
        self.assertEqual(actual, expected, label)
        self.assertEqual(json.loads(json.dumps(actual, allow_nan=False)), expected)
        self.assertEqual(lab.evaluate(n, inputs), expected)
    return test


for number, (_, fixtures) in lab.CASES.items():
    for index, row in enumerate(fixtures, start=1):
        setattr(RecipeTests, f"test_recipe_{number:02}_{index:02}", scenario(number, *row))


if __name__ == "__main__":
    unittest.main()

