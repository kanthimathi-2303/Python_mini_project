#!/usr/bin/env python3
# MIXED DATA STRUCTURES

# 21. Convert list of tuples to dictionary
lst = [(1, 'a'), (2, 'b'), (3, 'c')]
d = dict(lst)
print(d)


#22. Matrix transpose (list of lists)
matrix = [[1, 2, 3], [4, 5, 6]]
transpose = []

for i in range(len(matrix[0])):
    row = []
    for j in range(len(matrix)):
        row.append(matrix[j][i])
    transpose.append(row)

print(transpose)

#23. Group list elements by their type
data = [1, 'a', 2, 'b', 3.5, True, 'c']
result = {'int': [], 'str': [], 'float': [], 'bool': []}
for item in data:
    if isinstance(item, bool):
        result['bool'].append(item)
    elif isinstance(item, int):
        result['int'].append(item)
    elif isinstance(item, float):
        result['float'].append(item)
    elif isinstance(item, str):
        result['str'].append(item)

print(result)

#24. Create diagonal matrix pattern

size = 3
matrix = []

for i in range(size):
    row = []
    for j in range(size):
        if i == j:
            row.append(1)
        else:
            row.append(0)
    matrix.append(row)

print(matrix)


#25. Merge list and dictionary

lst = [1, 2, 3]
d = {'a': 10, 'b': 20}

# add list values
for i in range(len(lst)):
    result[i] = lst[i]

# add dictionary values
for key in d:
    result[key] = d[key]

print(result)

