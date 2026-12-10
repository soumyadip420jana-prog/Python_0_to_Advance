''' 
there are the 2 type of the constructer

 Types of constructors
1. Default / Non-parameterized constructor: Takes no additional arguments apart from self.
2. Parameterized constructor: Takes arguments to initialize object variables.
'''

#Default / Non-parameterized constructor:
class ClassName:
    def __init__(self): #it called autometically
        print("constructtor autometically called")

obj=ClassName()

#Constructor with parameters

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(this):
        print(f"the name is{this.name}, the Age {this.age}")

s1=Student("Soumyadip",20);
s1.display();