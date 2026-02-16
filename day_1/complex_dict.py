#!/usr/bin/env python3
#Complex dictionary

#6. Swap keys and values
d = {'a': 1, 'b': 2, 'c': 3}
new_dict = {}

for key in d:
    new_dict[d[key]] = key

print(new_dict)

#7.Filter dictionary by value threshold = 20
d1 = {'a': 10, 'b': 25, 'c': 15, 'd': 30}
new_d1 = {}
for key in d1:
    if(d1[key] > 20):
        new_d1[key] = d1[key]
print(new_d1)

#8.Nested dictionary value extraction
d2 ={'user': {'name': 'John', 'age': 30, 'city': 'NYC'}}

user_info = d2['user']
print(user_info.values())

#9.Increment all values by a number 10
d3 = {'a': 5, 'b': 10, 'c': 15}
for key in d3:
    d3[key] += 10
print(d3)

#10. Create frequency dictionary from list
d4 = [1, 2, 2, 3, 3, 3, 4]
freq = {}

for item in d4:
    if item in freq:
        freq[item] = freq[item] + 1
    else:
        freq[item] = 1

print(freq)

