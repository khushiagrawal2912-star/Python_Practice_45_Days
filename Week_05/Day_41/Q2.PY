class Book:
    def __init__(self,title,author,price):
        self.title = title
        self.author = author
        self.price = price
    def __str__(self):
        return f"Book:{self.title},author:{self.author},price:{self.price}"
b1 = Book("SQL","XYZ",0)
print(b1)