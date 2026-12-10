words = {
    "madad": "Help",
    "kursi": "Chair",
    "billi": "Cat"
}

word = input("Enter the word you want meaning of: ")

print(words[word])

d = {}#empty Dictonary

name = input("Enter friends name: ")
lang = input("Enter Language name: ")
d.update({name: lang})
print(d)