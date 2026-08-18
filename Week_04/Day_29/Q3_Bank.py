# Create a bank class with:
class Bank():
    bank_name = "SBI"                 #class variable
    def __init__(self , name , account_no):
        self.name       = name        # Instance variable
        self.account_no = account_no  # Instance variable
    def display(self):
        print(self.name , self.account_no)
s1 = Bank("KHUSHI AGARWAL" , 12000300400)
print(s1.bank_name)

s1.display()