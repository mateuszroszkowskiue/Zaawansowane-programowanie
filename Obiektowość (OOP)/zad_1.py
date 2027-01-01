from classes.student import Student

student1 = Student("Mateusz", [60, 80, 90])
student2 = Student("Damian", [20, 40, 50])

print(f"Student {student1.name}: {student1.is_passed()}")
print(f"Student {student2.name}: {student2.is_passed()}")
