'''
factorial(0) = 1
factorial(1) = 1
factorial(2) = 2 X 1
factorial(3) = 3 X 2 X 1
factorial(4) = 4 X 3 X 2 X 1
factorial(5) = 5 X 4 X 3 X 2 X 1
factorial(n) = n X n-1 X......3 X 2 X 1

factorial(n) = n * factorial(n-1)

recurtion is the process in which 
function call calling itself 
'''

n=int(input("enter the Number1:"))

def fun(n):
    if(n==0 or n==1):
        return 1
    return n*fun(n-1)

print(f"The  number is: {fun(n)}")