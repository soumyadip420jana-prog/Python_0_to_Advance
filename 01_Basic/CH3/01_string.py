a="Harry"#string is immutable

#string Slicing
nameshort=a[0:3] # start from index 0 all the way till 3 (excluding 3)
print(nameshort)

#negative_Slicing
name="harry"
print(name[-4:-1]);#starting from the last index -1(excluding -1)the last element


print(name[:4]) # is same as print(name[0:4])
print(name[1:]) # is same as print(name[1:5])
print(name[1:5])

#skip value slicing

# → start from index 0
# 7 → stop before index 7
# 2 → Take every second character (skip one character each time).


name = "ABCDEFGHIJ"

print(name[0:10:2])#the skip value at the last 1 


#output :- ACEGI

print(name[0:10:3])#skip the 2 values 

#output :- ADGJ