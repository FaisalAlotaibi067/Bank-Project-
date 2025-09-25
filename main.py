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
    
    def __init__(self,account_id, checking = 0, savings = 0):
     self.account_id = account_id 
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
           if amount > self.balance_checking:
               raise ValueError("insufficient funds")
           self.balance_checking -= amount
          elif account == "savings":
              if amount > self.balance_savings:
                  raise ValueError("insufficient funds")
              self.balance_savings -= amount
          else:
              raise ValueError("Invalid account type")
              
              
class Bank:
    def __init__(self,csv_file = "bank.csv"):
        self.csv_file = csv_file 
        self.accounts = {}
        self.load_accounts()
        
        
    def load_accounts(self):
        
        with open(self.csv_file, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                acc = Account(
                    account_id=row["account_id"],
                    first_name=row["first_name"],
                    last_name=row["last_name"],
                    password=row["password"],
                    checking=row["balance_checking"],
                    savings=row["balance_savings"]
                    
                )
                self.accounts[acc.account_id] = acc
                
    def transfer(self, from_acc, to_acc, amount):
        if from_acc not in self.accounts:
            raise ValueError("Accont does not exist")
        if to_acc not in self.accounts:
            raise ValueError("To Account not exist!")
        if amount <=0 :
            raise ValueError("You Dont have enough money")           
            
        from_acc = self.accounts[from_acc]
        to_acc = self.accounts[to_acc]
        
        from_acc.withdraw(amount)
        to_acc.deposit(amount)
                
                
    
          
              
              

     
     
    

        