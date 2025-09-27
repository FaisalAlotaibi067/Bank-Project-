import unittest 
import csv
from main import Account, Bank



class TestAcount(unittest.TestCase):
    
    def setUp(self):
        self.acc = Account(account_id=1,checking=1000, savings=5000)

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
            
class TestBank(unittest.TestCase):
    
    
    def setUp(self):
        self.bank = Bank("tests/bank.csv")
    
    def test_load_accounts(self):
        self.bank.load_accounts()
        self.assertTrue(len(self.bank.accounts) > 0)
        acc_ids = list(self.bank.accounts.keys())
        self.assertTrue(self.bank.accounts[acc_ids[0]].account.balance_checking > 0)
        self.assertTrue(self.bank.accounts[acc_ids[0]].account.balance_savings > 0)
        
        
        
        
    def test_add_customer(self):
        acc = self.bank.add_customer("Test", "User", "pass123", checking=100, savings=50 )
        self.assertIn(acc.account_id, self.bank.accounts)
        self.assertEqual(acc.account.balance_checking, 100)
        self.assertEqual(acc.account.balance_savings, 50)
        
        
        