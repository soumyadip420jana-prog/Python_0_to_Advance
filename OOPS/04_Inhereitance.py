'''
Types of inheritance in Python

1. Single Inheritance

--One child inherits from one parent.

2. Multiple Inheritance

--One child inherits from multiple parents.

3. Multilevel Inheritance

--A child class inherits from another child class.

4. Hierarchical Inheritance

--Multiple child classes inherit from one parent.

5. Hybrid Inheritance

--Combination of two or more types of inheritance.
'''

# Single Inheritance
class Father:
    def show(self):
        print("This is Father class")

class Son(Father):
    def display(self):
        print("This is Son class")

s1=Son();
s1.display()


#Multiple Inheritance

class Father:
    def father(self):
        print("This is Father")

class Mother:
    def mother(self):
        print("This is Mother")

class Child(Father, Mother):
    def child(self):
        print("This is Child")

c1 = Child()

c1.father()
c1.mother()
c1.child()

#3. Multilevel Inheritance
# Grandfather → Father → Son
class Grandfather:
    def grandfather(self):
        print("This is Grandfather")

class Father(Grandfather):
    def father(self):
        print("This is Father")

class Son(Father):
    def son(self):
        print("This is Son")

s1 = Son()

s1.grandfather()
s1.father()
s1.son()

#Hierarchical Inheritance
class Father:
    def show(self):
        print("This is Father")

class Son(Father):
    def son(self):
        print("This is Son")

class Daughter(Father):
    def daughter(self):
        print("This is Daughter")

s1 = Son()
d1 = Daughter()

s1.show()
s1.son()

d1.show()
d1.daughter()
