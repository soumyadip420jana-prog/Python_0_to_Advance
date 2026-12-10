class emp:
    lan="py"
    salary=1200000

    def get(this):
        print(f"The language if{this.lan} . the salary is{this.salary}")

    def greet(self):
        print("good morning Every-One");

#if the method can not take any Attribute

    @staticmethod
    def hi():
        print("haiiiiii");



habi=emp();
habi.hi()