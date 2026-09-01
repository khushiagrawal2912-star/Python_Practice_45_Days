# Abstract class:
#create pay type:

from abc import ABC , abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
class UPI(Payment):
    def pay(self):
        print("Payment through UPI")
upi = UPI()
upi.pay()

class Card(Payment):
    def pay(self):
        print("Payment through Card")

card = Card()
card.pay()