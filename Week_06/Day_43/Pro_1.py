# Create BankAccount Class.
#account_holder
#account_number
#balance

class BankAccount:
    def __init__(self,account_holder,account_number,balance):
         self.account_holder = account_holder
         self.account_number = account_number
         self.balance = balance
    def display_account(self):
         print(self.account_holder,self.account_number,self.balance)
bank = BankAccount('khushi' ,100020030040,2000000)
bank.display_account()