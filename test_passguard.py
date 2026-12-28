import unittest

from passguard import evaluate


class TestPassGuard(unittest.TestCase):

    def test_common_password_is_weak(self):
        self.assertEqual(evaluate("abc123")[1], "Weak")

    def test_disguised_common_password_is_weak(self):
        self.assertEqual(evaluate("Password123!")[1], "Weak")

    def test_pattern_lowers_rating(self):
        self.assertEqual(evaluate("Sunny!Day1234x")[1], "Medium")

    def test_long_mixed_password_is_strong(self):
        self.assertEqual(evaluate("Blue!Tiger7Runs@Far")[1], "Strong")

    def test_missing_symbol_gives_tip(self):
        tips = evaluate("BlueTiger7Runs")[2]
        self.assertIn("Add at least one symbol", tips)


if __name__ == "__main__":
    unittest.main()