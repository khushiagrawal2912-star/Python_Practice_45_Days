# Create a BankAccount class:
class BankAccount:
    def __init__(self,account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    @property
    def balance (self):
        return self.__balance
    
    @balance.setter
    def balance(self,balance):
        if balance>=0:
            self.__balance = balance
        else:
            print("invalid value")
s1 = BankAccount("Khushi agarwal" , 1000000000)
print(s1.balance)
s1.balance = 2000000000
print(s1.balance)