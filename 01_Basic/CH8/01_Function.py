#Function Defination
def fun():
        a = int(input("Enter your number: "))
        b = int(input("Enter your number: "))
        c = int(input("Enter your number: "))
        
        average = (a + b + c)/3
        print(average)


fun();#Function Call

'''
- Built-in function = Already created by Python. {len,print}
- User-defined function = Created by the programmer using def.(fun1,fun2)
'''

def fun1(name):
        print("Good Day," +name)

fun1("habi")