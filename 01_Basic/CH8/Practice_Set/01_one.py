'''
use the function to find the greatest element

'''
def greatest(a, b, c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>b and c>a):
        return c

a = 1
b = 23
c = 3

print(greatest(a, b, c))

#write the program to celcias to farenhite
f=int(input("Enter the Tempera"))
def f_to_c(f):
    return 5*(f-32)/9

print(f_to_c(f))

