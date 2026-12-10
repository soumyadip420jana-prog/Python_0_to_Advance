try:

    a=int(input("Hey,Enter a Number:"))

    print(a)
except Exception as e:
    print(e);

'''
We use raise when 
we want to stop the program and show an error message.'''


f = int(input("Hey, Enter a Number:"))
c = int(input("Hey, Enter a Number:"))

if(c==0):
    raise ZeroDivisionError("ERROR!!!!!!")
else:
    print(f"the divition is {f/c}")