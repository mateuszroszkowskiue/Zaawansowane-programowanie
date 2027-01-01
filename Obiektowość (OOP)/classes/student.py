class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        average = sum(self.marks) / len(self.marks)

        return average > 50

    def __str__(self):
        avg = sum(self.marks) / len(self.marks)
        return f"Student: {self.name} (Średnia: {avg:.1f})"
