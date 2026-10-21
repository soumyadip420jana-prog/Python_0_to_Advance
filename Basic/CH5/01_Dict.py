#like a object type
# PROPERTIES OF PYTHON DICTIONARIES
# 1. It is unordered.
# 2. It is mutable.
# 3. It is indexed.
# 4. Cannot contain duplicate keys.

d = {} # Empty dictionary
marks = {#key,value
    "Harry": 100,
    "Shubham": 56,
    "Rohan": 23
}


print(marks, type(marks))
# there will be no indexing
print(marks[0]);#it comes error5

#but we do like this
print(marks["Harry"])

