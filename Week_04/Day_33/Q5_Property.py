class student:
    def __init__(self,math , phy , chem):
        self.math = math
        self.phy = phy
        self.chem = chem
    @property
    def percentage(self):
        return str((self.phy + self.math + self.chem)/3)+"%"

stu1 = student(98,97,96)
print(stu1.percentage)

stu1.phy = 90
print(stu1.percentage)
        