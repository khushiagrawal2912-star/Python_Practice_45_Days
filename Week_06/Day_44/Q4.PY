# Create a dictionary of 5 students with their marks.
# then use a loop to print the names of students who 
#scored more than 8 marks.

students = {
    "Coder"  : 9.5,
    "Spotify": 9,
    "Gungun" : 8,
    "Rafii"  :7.5,
    "Neelam" :6.5,

}

for name,marks in students.items():
    if marks >8:
        print(name)
    else:
        print("less than 8 marks name" , name)