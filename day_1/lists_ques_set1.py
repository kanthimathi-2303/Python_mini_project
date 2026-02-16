#!/usr/bin/env python3

#LISTS

#1.Remove element at specific index

lst = eval(input("Enter list: "))
del lst[2]   
print(lst)

#2.Get first 3 and last 3 elements
lst1=lst = eval(input("Enter list 1: "))
join = lst[:3]+lst[-3:]
print(join)

#3.Reverse every alternate element
lst2=lst = eval(input("Enter list 2: "))
lst[1],lst[5] = lst[5],lst[1]
print(lst)

#4.Get elements at even indices

lst3=lst = eval(input("Enter list 3: "))
lst_even = [];
for i in range (0,len(lst3)):
    if(i%2 == 0):
        lst_even.append(lst[i])
print(lst_even)


#5. Concatenate three lists

lst_res = []

for i in range(3):
    lst4 = eval(input("Enter list: "))
    lst_res += lst4

print(lst_res)

#6.Replace element at index
lst5 = eval(input("Enter list 5: "))
lst5[2] = 99
print(lst5)

#7.Get middle element(s)

lst6 = eval(input("Enter list 6:"))
l = len(lst6)
if(l%2==0):
	mid = l/2
else:
	mid = (l+1)/2
print(mid)

#8. Repeat a list n times

lst7 = eval(input("Enter list 7:"))
lst7_1 = lst7*3
print(lst7_1)

#9.Check if element exists
lst8 = eval(input("Enter list 8:"))
print(3 in lst8)

#10.	Get every 3rd element
lst9_1 = []
lst9 = eval(input("Enter list 9:"))
for i in range(2,len(lst9),3):
		lst9_1.append(lst9[i])
print(lst9_1)


