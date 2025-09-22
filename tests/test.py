import unittest 
# test_customer.py
import unittest
import csv
from main import Customer

class TestCustomer(unittest.TestCase):

    def setUp(self):
        # نقرأ أول صف من CSV لاختبارات Customer
        try:
            with open("bank.csv", newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                row = next(reader)  # أول عميل
                self.customer = Customer(
                    account_id=row['account_id'],
                    first_name=row['frst_name'],
                    last_name=row['last_name'],
                    password=row['password']
                )
        except FileNotFoundError:
            self.fail("bank.csv file not found.")
        except Exception as e:
            self.fail(f"Error reading CSV: {e}")

    def test_customer_creation(self):
        self.assertIsInstance(self.customer, Customer)

    def test_customer_attributes(self):
        self.assertTrue(hasattr(self.customer, "account_id"))
        self.assertTrue(hasattr(self.customer, "first_name"))
        self.assertTrue(hasattr(self.customer, "last_name"))
        self.assertTrue(hasattr(self.customer, "password"))
        self.assertTrue(hasattr(self.customer, "active"))
        self.assertTrue(hasattr(self.customer, "overdrafts"))

    def test_customer_values(self):
        # تأكد أن القيم مأخوذة من CSV بشكل صحيح
        self.assertEqual(self.customer.account_id, "10001")
        self.assertEqual(self.customer.first_name, "suresh")
        self.assertEqual(self.customer.last_name, "sigera")
        self.assertEqual(self.customer.password, "juagw362")
        self.assertTrue(self.customer.active)
        self.assertEqual(self.customer.overdrafts, 0)

if __name__ == "__main__":
    unittest.main()
