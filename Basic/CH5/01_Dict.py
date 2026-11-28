#like a object type
# PROPERTIES OF PYTHON DICTIONARIES
# 1. It is unordered.
# 2. It is mutable.
# 3. It is indexed.
# 4. Cannot contain duplicate keys.
#Collection of key-value pairs

d = {} # Empty dictionary
marks = {#key,value
    "Harry": 100,
    "Shubham": 56,
    "Rohan": 23,
    "2":50
}


print(marks, type(marks))
# there will be no indexing
print(marks[0]);#it comes error5

#but we do like this
print(marks["Harry"])
print(marks["2"])

