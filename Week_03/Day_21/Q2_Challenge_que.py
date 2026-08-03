# def students(**details):
#     for key,value in details.items():
#         print(key,":",value)
# students(name="khushi",age = 18 , price = 1000)


def students(**details):
    for value in details.values():
        print(value)
students(name = "khushi",age = 18,price = 1000)