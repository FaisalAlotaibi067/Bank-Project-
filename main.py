import csv 

class Customer : 
    
    id  = 0 
    def __init__(self, first_name, last_name, password, account_id=None, checking=0, savings=0):
         
        if account_id is None:
             
            Customer.id += 1
            self.account_id = Customer.id
        else:
            self.account_id = int(account_id)
             
        self.first_name = first_name 
        self.last_name = last_name 
        self.password = password
        self.overdraft = 0 
        self.active = True
        self.account = Account(self.account_id, checking, savings)
         
        
class Account:
    
    overdraft_limit = -100
    fee = 35
    max_overdrafts = 2
    
    def __init__(self,account_id, checking = 0, savings = 0):
     self.account_id = account_id 
     self.balance_checking = float(checking)
     self.balance_savings = float(savings)
     self.overdraft = 0
     self.active = True
     
     
    def deposit(self, amount, account="checking"):
          if not self.active:
              print("Account is not active")
          if amount < 0:
               print("Amount must be positive.")
          if account == "checking":
              self.balance_checking += amount
          elif account=="savings":
              self.balance_savings += amount
          else:
              print("invalid account type")
          
          self.reactive()
          
          
    def reactive(self):
        if self.balance_checking >= 0 :
            self.active = True
            self.overdraft = 0       
          
          
    def withdraw(self, amount, account="checking"):  
        if not self.active:
            print("Account is not active")
            return
        if amount < 0:
          print("Amount must be positive.")
          return

        if account == "checking":
            if amount > self.balance_checking - amount < self.overdraft_limit:
               print("Insufficient funds including overdraft limit")
               return
            self.balance_checking -= amount
            if self.balance_checking < 0:
              self.balance_checking -= self.fee
              if self.balance_checking < self.overdraft_limit:
                 self.balance_checking = self.overdraft_limit
              self.overdraft += 1
              print("overdraft applied")

                
        elif account == "savings":
            if amount > self.balance_savings - amount < self.overdraft_limit: 
               print("Overdraft limit reached")
            self.balance_savings -= amount
            if self.balance_savings < 0:
              self.balance_savings -= self.fee 
              self.overdraft += 1
             
        else:
             print("Invalid account type")
         
        if self.overdraft >= self.max_overdrafts:
              self.active = False
        else: print("Account is not active due too many overdrafts")
              
              
class Bank:
    def __init__(self,csv_file = "./bank.csv"):
        self.csv_file = csv_file 
        self.accounts = {}
        self.load_accounts()
        
        
    def load_accounts(self):
        
        with open(self.csv_file, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                acc = Customer(
                    account_id=row["account_id"],
                    first_name=row["first_name"],
                    last_name=row["last_name"],
                    password=row["password"],
                    checking=float(row["balance_checking"]),
                    savings=float(row["balance_savings"])
                    
                )
                acc.account.overdraft = int(row.get("overdraft", 0 ))
                self.accounts[acc.account_id] = acc
    
    
    
    def add_customer(self, first_name, last_name, password, checking=0, savings=0):
        new_customer = Customer(first_name, last_name, password, checking=checking, savings=savings)
        self.accounts[new_customer.account_id] = new_customer 
        return new_customer
    
    
    
    def save_accounts(self):
        with open(self.csv_file, "w", ) as f:
             fieldnames = ["account_id","first_name","last_name", "password", "balance_checking", "balance_savings", "overdraft"]
             writer = csv.DictWriter(f, fieldnames=fieldnames)
             writer.writeheader()
             for acc in self.accounts.values():
                 writer.writerow({
                     "account_id": acc.account_id,
                     "first_name": acc.first_name,
                     "last_name": acc.last_name,
                     "password": acc.password,
                     "balance_checking": acc.account.balance_checking,
                     "balance_savings": acc.account.balance_savings,
                     "overdraft": acc.account.overdraft
                     
                     
                 })     
    
                
    def transfer(self, from_acc, to_acc, amount):
        if from_acc not in self.accounts:
            print("Account does not exist")
        if to_acc not in self.accounts:
            print("To Account not exist!")
        if amount <=0 :
            print("Amount must be positive")           
            
        from_customer = self.accounts[from_acc]
        to_customer = self.accounts[to_acc]
        
        from_customer.account.withdraw(amount)
        to_customer.account.deposit(amount)
        self.save_accounts()
    
    
    def deposit(self, acc_id, amount, account="checking"):
        if acc_id not in self.accounts:
            print("Account does not exist")
        self.accounts[acc_id].account.deposit(amount, account)
        self.save_accounts()    
        
        
    def withdraw(self, acc_id, amount, account="checking"):
        if acc_id not in self.accounts:
            print("Account does not exist")
        self.accounts[acc_id].account.withdraw(amount, account)
        self.save_accounts()    
        
    
    def transfer_between(self, acc_id, amount, from_account="checking"):
        if from_account == "checking":
            to_account = "savings"
            self.accounts[acc_id].account.withdraw(amount, from_account)
            self.accounts[acc_id].account.deposit(amount, to_account)
            
                        
        elif from_account == "savings":
            to_account = "checking"
            self.accounts[acc_id].account.withdraw(amount, from_account)
            self.accounts[acc_id].account.deposit(amount, to_account)
             
        self.save_accounts()    
def main():
    bank = Bank("./bank.csv")
    while True:
        print("\n=== Welcome to ACME ")
        print("1 - Login")
        print("2 - Register")
        print("0 - Exit")
        choice = input("Choose Number:")
        
        if choice == "1":            
            acc_id = int(input("Enter your account ID: "))
            if acc_id == 0 :
                break
            password = input("Enter password: ")
            
            if acc_id not in bank.accounts or bank.accounts[acc_id].password != password:
                print("invalid ID or password , try again")
                continue 
            print(f"Welcome {bank.accounts[acc_id].first_name}!")
            
            
            while True:
                print("\n1. show Balance ")
                print("2 - Deposit")
                print("3 - Withdreaw")
                print("4 - Transfer")
                print("5 - Transfer Between Your Accounts ")
                print("6 - logout")
                choice = input("Choose Number: ")
                    
                    
                if choice == "1":
                    acc = bank.accounts[acc_id]
                    print(f"Checking: {acc.account.balance_checking}")
                    print(f"Savings: {acc.account.balance_savings}")
                        
                        
                elif choice == "2":
                    amt = float(input("Enter amount to deposit: "))
                    bank.deposit(acc_id, amt, "checking")
                    
                    
                elif choice == "3":
                    amt = float(input("Enter amount to Withdraw: "))
                    bank.withdraw(acc_id, amt, "checking")
                        
                        
                        
                elif choice == "4": 
                    target_id = int(input("Enter target account ID: "))
                    amt = float(input("Enter amount to transfer: "))
                    bank.transfer(acc_id, target_id, amt )
                    print("Transfer completed ")
                    
                    
                elif choice == "5":
                    amt = float(input("Enter amount to transfer:"))
                    print("Choose from account:\n1 - Checking\n2 - Savings")
                    from_choice = input("Choose number: ")
                    if from_choice == "1":
                        bank.transfer_between(acc_id, amt, "checking")
                    elif from_choice == "2":
                        bank.transfer_between(acc_id, amt, "savings")
                    else:
                        print("Invalid choice")
                    print("Transfer completed")        
                        
                        
                elif choice == "6": 
                    print("logging out")
                    break
                else:
                    print("Invalid option")    
        
        
        elif choice == "2":
            first_name = input("First Name: ")
            last_name = input("Last Name:")
            password = input("Password: ")
            new_acc = bank.add_customer(first_name, last_name, password)
            bank.save_accounts()
            print(f"Account Created Your ID: {new_acc.account_id}")
                     
                
                
                
if __name__ == "__main__":                
    main()