#can access the perents calss

class Father:
    def __init__(self,name):
        self.name=name;

class Son(Father):
    def __init__(self, name,age):
        super().__init__(name)
        self.age=age;

    def display(self):
        print(f"Name :{self.name},Age:{self.age}")

s1=Son("Soumyadip",20)
s1.display()