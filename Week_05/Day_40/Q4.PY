#CREATE SQUARE USE TO STATICMETHOD:

class Calculator:
    @staticmethod
    def Square(a):
        return a*a
    @staticmethod
    def Cube(a):
        return a*a*a

print(Calculator.Square(10))
print(Calculator.Cube(30))