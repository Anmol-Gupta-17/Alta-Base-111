class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s = Student(input(), int(input()))
print(s.name, s.marks)
