import csv 

class Customer : 
    
    Id  = 0 
    def __init__(self, first_name, last_name, password):
         Customer.id += 1 
         self.account_id = Customer.Id
         self.first_name = first_name 
         self.last_name = last_name 
         self.password = password
         self.overdrafts = 0 
         self.active = True
         
         
        
class Account:
    
    overdrafts = -100
    Fee = 35
    
    def __init__(self, checking = 0, savings = 0):
     self.balance_checking = float(checking)
     self.balance_savings = float(savings)
     
     
    def deposit(self, amount, account="checking"):
          if amount < 0:
               raise ValueError("Amount must be positive.")
          if account == "checking":
              self.balance_checking += amount
          else:
              self.balance_savings += amount
              
    def withdraw(self, amount, account="checking"):
          if amount < 0:
               raise ValueError("Amount must be positive.")
          if account == "checking":
              self.balance_checking -= amount
          else:
              self.balance_savings -= amount
              
              
class Bank:
    def __init__(self,csv_file = "bank.csv"):
        self.csv_file = csv_file 
        self.accounts = {}
        self.load_accounts()

    
        
        
    
          
              
              

     
     
    

        