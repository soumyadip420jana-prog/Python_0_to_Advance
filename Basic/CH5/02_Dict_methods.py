

marks = {#key,value
    "Harry": 100,
    "Shubham": 56,
    "Rohan": 23,
    0: "Harry"
}
print(marks.items())#returns in the tuple from
print(marks.keys());
print(marks.values())

#the value will update and the not_avalible name will be add.
marks.update({"Harry": 99, "Renuka": 100})
print(marks);


print(marks.get("Harry2")) # Prints None
print(marks["Harry2"]) # Returns an error

