#while loop

i=1;
while(i<6):
    print(i)
    i=i+1;

#list using the while loop
l = [1, "Harry", False, "This", "Rohan", "Shubham", "Shubhi"]

i = 0

while(i<len(l)):
    print(l[i])
    i +=1
 

#for loop
for i in range(0,100,3):# 3 is the Stape jump
    print(i);

## For Loop with Lists
l = [1, 4, 6, 234, 6, 764]
for i in l:
    print(i)

## For Loop with Tuples
t = (6, 231, 75, 122)
for i in t:
    print(i)

## For Loop with Strings
s = "Harry"
for i in s:
    print(i)
