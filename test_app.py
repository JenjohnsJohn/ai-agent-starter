import unittest
import app


class Tests(unittest.TestCase):
    def test_limits(self):
        plan = ["tea", "finish"]
        self.assertEqual(app.run(plan, {"tea": 4}, 2), ("complete", [("tea", 4)]))
        self.assertEqual(app.run(plan, {"tea": 4}, 1)[0], "budget")
        self.assertEqual(app.run(["write"], {}, 1), ("blocked", []))
        with self.assertRaises(ValueError):
            app.run([], {}, 0)
