import unittest
import bank_system as bank


class BankTest(unittest.TestCase):
    def setUp(self):
        self.acc = bank.create_account("Test User")

    def test_deposit_and_withdraw(self):
        bank.change_balance(self.acc, 500, "deposit")
        self.assertEqual(bank.change_balance(self.acc, 200, "withdraw"), 300)
        self.assertEqual(len(bank.history(self.acc)), 2)

    def test_insufficient_balance(self):
        with self.assertRaises(ValueError):
            bank.change_balance(self.acc, 100, "withdraw")

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            bank.change_balance(self.acc, -5, "deposit")


if __name__ == "__main__":
    unittest.main()