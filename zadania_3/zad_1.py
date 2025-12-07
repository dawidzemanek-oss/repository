class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def is_passed(self) -> bool:
        return (sum(self.marks)/len(self.marks))>50

student1 = student("Adam", [70, 80, 40])
student2 = student("Ewa", [20, 30, 40])
print(f'student1: {student1.is_passed()} \nstudent2: {student2.is_passed()}')