t = (1, 2, 3, 2, 4, 2)

# 1. count()
print(t.count(2))  # Output: 3

# 2. index()
print(t.index(3))  # Output: 2


# count() → Counts occurrences.

# index() → Finds the first index.

# Tuples are immutable, so methods like append(), remove(), and sort() are not available for tuples.

#concatinate
t1 = (10, 20)
t2 = ("Hello", "Python")

print(t1 + t2)

#sum
l=[1,2,3,10]
print(sum(l));