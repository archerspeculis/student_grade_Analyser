# student.py

class Student:
    def __init__(self, name, usn, marks):
        self.name = name
        self.usn = usn
        self.marks = marks
        self.average = self.calculate_average()
        self.grade = self.assign_grade()

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)

    def assign_grade(self):
        avg = self.average

        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B+"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"