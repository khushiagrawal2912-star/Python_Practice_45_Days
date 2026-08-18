class person:
    name = "khushi agarwal"

    def changeName(self,name):
        person.name = name


p1 = person()
p1.changeName("coder")
print(p1.name)
print(person.name)