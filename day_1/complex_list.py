#!/usr/bin/env python3

#Complex List

#1.Remove elements at multiple indices

lst = [10, 20, 30, 40, 50, 60, 70]
indices = [1, 3, 5]

indices.sort(reverse = True)

for i in indices:
    lst.pop(i)

print(lst)

#2.Swap first half with second half

lst1 = [1, 2, 3, 4, 5, 6]
l = len(lst1)
if(l%2 == 0):
    h = l//2
else:
    h = (l+1)//2
h1 = lst1[:h]
h2 = lst1[h:]
print(h2+h1)

#3. Extract alternating pairs
lst2 = [1, 2, 3, 4, 5, 6, 7, 8]
result = []

for i in range(0, len(lst2), 4):
    pair = [lst2[i], lst2[i+1]]
    result.append(pair)

print(result)

#4. Reverse sublists
lst = [1, 2, 3, 4, 5, 6]

first = lst[0]          
middle = lst[1:5]       
last = lst[-1]         

middle.reverse()       

result = [first] + middle + [last]

print(result)

#5. Interleave two lists without zip

list1 = [1, 3, 5]
list2 = [2, 4, 6]

result = []

for i in range(len(list1)):
    result = result + [list1[i], list2[i]]

print(result)

