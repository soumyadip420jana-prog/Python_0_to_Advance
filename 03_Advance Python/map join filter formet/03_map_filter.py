
from functools import redduce
#map example
l=[1,2,3,4,5,6]

'''
we use the lambda function

A lambda function is used to write a small function in just one line.
'''
squre=lambda x:x*x;

squlist=map(squre,l)
print(list(squlist))

# Filter Example
def even(n):
    if (n%2 == 0):
        return True 
    return False

onlyEven= filter(even, l)
print(list(onlyEven))

# Reduce Example
def sum(a, b):
    return a + b

mul = lambda x,y:x*y

print(reduce(sum, l))
print(reduce(mul, l))




''' 
all the fun reduce(),map(),filter()
 take a function and list
'''
