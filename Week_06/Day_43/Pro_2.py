# create backaccount and add deposit functionnality
#account_holder
#account_number
#balance

class BankAccount:
    def __init__(self,account_holder,account_number,balance):  #constructor
         self.account_holder = account_holder
         self.account_number = account_number
         self.balance = balance
    def display_account(self):    #method
         print(self.account_holder,self.account_number,self.balance)
    def deposit(self,amount):
         self.balance = self.balance+amount
bank = BankAccount("Khushi" , 1000200030040,3000000)
bank.display_account()
bank.deposit(500)
bank.display_account()