import unittest 
from main import Account



class TestAcount(unittest.TestCase):
    
    def setUp(self):
        self.acc = Account(1000, 5000)

    def test_initial_balance(self):
        self.assertEqual(self.acc.balance_checking, 1000)
        self.assertEqual(self.acc.balance_savings, 5000)

    def test_deposit_checking(self):
        self.acc.deposit(500)
        self.assertEqual(self.acc.balance_checking, 1500)

    def test_deposit_savings(self):
        self.acc.deposit(500, "savings")
        self.assertEqual(self.acc.balance_savings, 5500)

    def test_withdraw_checking(self):
        self.acc.withdraw(200)
        self.assertEqual(self.acc.balance_checking, 800)

    def test_withdraw_savings(self):
        self.acc.withdraw(1000, "savings")
        self.assertEqual(self.acc.balance_savings, 4000)

    def test_negative_deposit(self):
        with self.assertRaises(ValueError):
            self.acc.deposit(-100)

    def test_negative_withdraw(self):
        with self.assertRaises(ValueError):
            self.acc.withdraw(-100)