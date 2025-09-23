import csv 

class Customer : 
    
    def __init__(self, account_id, first_name, last_name, password):
         self.account_id = account_id
         self.first_name = first_name 
         self.last_name = last_name 
         self.password = password
         self.overdrafts = 0 
         self.active = True
         
         
        
class Account:
    
    overdrafts = -100
    Fee = 35
    
    def __init__(self, checking = 0, savings = 0):
     self.balnce_checking = float(checking)
     self.balance_savings = float(savings)
     
     
    def deposit(self, amount, account="checking"):
          if amount < 0:
               raise ValueError("Amount must be positive.")
          if account == "checking":
              self.balnce_checking += amount
          else:
              self.balance_savings += amount
              
    def Withdraw(self, amount, account="checking"):
          if amount < 0:
               raise ValueError("Amount must be positive.")
          if account == "checking":
              self.balnce_checking -= amount
          else:
              self.balance_savings -= amount
          
              
              

     
     
    

        