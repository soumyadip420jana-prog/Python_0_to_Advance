'''
@property	:--Get or read a value
@student_age.setter:---	Change a value
@student_age.deleter:---Delete a value
'''

class Student:
    def __init__(self, age):
        self.age = age

    @property
    def student_age(self):
        return self.age

    @student_age.setter
    def student_age(self, value):
        if value >= 0:
            self.age = value
        else:
            print("Age cannot be negative")

s1 = Student(20)

print(s1.student_age)

s1.student_age = 25
print(s1.student_age)

s1.student_age = -5