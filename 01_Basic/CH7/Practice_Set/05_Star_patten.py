'''
For n=3;


  *
 ***
*****

'''
n=int(input("Enter the number:  "))

for i in range(1,n+1):
    print(" "* (n-i),end="") #end="" prevends to add the new line
    print("*"*(2*i-1),end="")
    print(" ")