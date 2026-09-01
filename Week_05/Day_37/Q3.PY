# Encapsulation = Data + Controlled Access

class Mobile:
    def __init__(self , instagram , document , passoword):
        self.instagram = instagram   #Pulbic attribute
        self._document = document    #Protected attribute
        self.__passoword = passoword #private attribute
    def get_passoword(self):         #getter
        return self.__passoword

    def set_passoword(self,passoword): #setter
        self.__passoword = passoword
s1 = Mobile("goyal_girl001" ,"college notes","khushiii")
print(s1.get_passoword())
s1.set_passoword("coder11")
print(s1.get_passoword())