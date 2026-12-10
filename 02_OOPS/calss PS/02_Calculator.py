class Calculator:
    def __init__(self,n):
        self.n=n;

    def squre(self):
        print(f"The squre is{self.n*self.n}")

a=Calculator(4)
a.squre();