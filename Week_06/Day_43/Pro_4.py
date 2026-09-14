 # check the balance:

class BankAccount:
    def __init__(self,account_holder,account_number,balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
    def display_account(self):
        print(self.account_holder,self.account_number,self.balance)

    def deposite(self,amount):
        self.balance = self.balance + amount
        print("Amount Deposited:",amount)

    def withdraw(self,amount):
        if amount <= self.balance - amount:
            self.balance = self.balance+amount
            print("Amount withdraw:",amount)
        else:
            print("Insufficient Balance")

    def check_balance(self):
        print("Current balance:",self.balance)
bank = BankAccount("khushi" , 1000300040050 ,300000)

bank.display_account()
bank.deposite(1000)
bank.withdraw(2000)
bank.check_balance()
