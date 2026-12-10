'''
The Walrus Operator (:=) is used to assign a value to a variable and 
use that value in an expression at the same time.
'''

#Nornal
n = len("Python")

if n > 5:
    print(n)


#walrus 

if(n:=len("Python"))>5:
    print(n)