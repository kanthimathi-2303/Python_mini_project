#!/usr/bin/env python3

#Dictionaries

#1. Add new key-value pair

d1 = {'a': 1, 'b': 2}
d1['c'] = 3
print(d1)

#2. Get value with default

d2 = {'a': 1, 'b': 2}
print(d2.get('c',0))

#3. Update value for existing key

d3 = {'a': 1, 'b': 2}
d3['a'] = 10
print(d3)

#4. Merge two dictionaries

d4 = {'a': 1, 'b': 2}
d5 = {'c': 3, 'd': 4}
d4.update(d5)
print(d4)

#5. Get all keys

d6 = {'a': 1, 'b': 2, 'c': 3}
print(d6.keys())

#6. Get all values

d7 = {'a': 1, 'b': 2, 'c': 3}
print(d7.values())

#7. Remove a key

d8 = {'a': 1, 'b': 2, 'c': 3}
del d8['b']
print(d8)

#8. Check if key exists

d9 = {'a': 1, 'b': 2}
print('a' in d9)

#9. Get dictionary length

d10 = {'a': 1, 'b': 2, 'c': 3}
print(len(d10))

#10. Create dictionary from two lists

keys = ['a', 'b', 'c']
values = [1, 2, 3]
d11 = dict(zip(keys,values))
print(d11)

