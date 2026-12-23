"""Boundary tests for the hackathon team scenario (Scenario A)."""

import unittest

from rules import can_register, team_status


# Required four test cases: two limits and two special-rule boundaries.
LIMIT_CASES = [
    ((3, True, 48), True),   # TC1: minimum team size and closing boundary
    ((6, True, 48), False),  # TC2: one member above the maximum
]

SPECIAL_CASES = [
    ((2, 23), "waiting"),    # TC3: just before the 24-hour deadline
    ((2, 24), "cancelled"),  # TC4: exactly at the 24-hour deadline
]


class TestHackathonRules(unittest.TestCase):
    def test_limit_cases(self):
        for inputs, expected in LIMIT_CASES:
            with self.subTest(inputs=inputs):
                self.assertEqual(can_register(*inputs), expected)

    def test_special_cases(self):
        for inputs, expected in SPECIAL_CASES:
            with self.subTest(inputs=inputs):
                self.assertEqual(team_status(*inputs), expected)
    
    def test_registration_special_rules(self):
        # Registration less than 48 hours before the event
        self.assertFalse(can_register(3, True, 47))

        # Team must include a designer
        self.assertFalse(can_register(3, False, 48))

        # Maximum valid team size
        self.assertTrue(can_register(5, True, 48))

    def test_valid_team_remains_active(self):
        self.assertEqual(team_status(3, 30), "active")

    def test_invalid_inputs_are_rejected(self):
        self.assertFalse(can_register(3, "yes", 48))
        with self.assertRaises(ValueError):
            team_status(-1, 2)


if __name__ == "__main__":
    unittest.main()
