students_name = ["Chidinma", "Ebuka", "Akinde", "Precious", "Peace", "Amanda"] # list of strings

# print(students_name)
# students_name.remove("Amanda")
# for x in students_name:
    
# print(students_name)

for student in students_name:
    if student.startswith("A"):
        students_name.remove(student)
print(students_name)

print(students_name[0])