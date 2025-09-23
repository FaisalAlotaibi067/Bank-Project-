import unittest
from main import Account

class TestAccount(unittest.TestCase):
    def setUp(self):
        self.acc = Account(checking=100.0, savings=50.0)
