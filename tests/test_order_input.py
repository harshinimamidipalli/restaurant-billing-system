import unittest
from unittest.mock import patch

from main import calculate_total, take_order


class TakeOrderTests(unittest.TestCase):
    @patch("builtins.input", side_effect=[
        "abc", "99", "1", "nope", "1", "0", "1", "-2", "1", "2", "0"
    ])
    def test_rejects_invalid_choices_and_quantities(self, _mock_input):
        order = take_order()

        self.assertEqual(
            order,
            [{"item": "Idli", "qty": 2, "price": 40}],
        )
        self.assertEqual(calculate_total(order), 80)

    @patch("builtins.input", side_effect=["0"])
    def test_zero_menu_choice_exits_without_order(self, _mock_input):
        self.assertEqual(take_order(), [])

    @patch("builtins.input", side_effect=["2", "3", "0"])
    def test_accepts_valid_menu_item_and_quantity(self, _mock_input):
        order = take_order()

        self.assertEqual(
            order,
            [{"item": "Dosa", "qty": 3, "price": 50}],
        )
        self.assertEqual(calculate_total(order), 150)


if __name__ == "__main__":
    unittest.main()
