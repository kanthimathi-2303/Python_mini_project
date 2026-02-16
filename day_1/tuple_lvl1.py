#!/usr/bin/env python3

#Tuples

#1. Join two tuples

tp_1 = (1,2,3)
tp_2 = (4,5,6)
print(tp_1 + tp_2)

#2. Get element at negative index

tp_3 = (10,20,30,40,50)
print(tp_3[-2])

#3. Create tuple with single element

tp_4 = tuple([5])
print(tp_4)

#4. Slice tuple from index 2 to 5

tp_5 = (0, 1, 2, 3, 4, 5, 6, 7)
print(tp_5[2:6])

#5. Repeat tuple

tp_6 = (1,2)
print(tp_6*4)

#6. Find length of tuple

tp_7 = (10, 20, 30, 40)
print(len(tp_7))

#7. Check if value exists in tuple

tp_8 = (1, 2, 3, 4)
print(3 in tp_8)

#8. Get first and last element

tp_9 = (5, 10, 15, 20, 25)
print((tp_9[0], tp_9[-1]))

#9. Convert list to tuple

lst = [1, 2, 3, 4]
tp_10 = tuple(lst)
print(tp_10)

#10. Unpack first 2 and rest

tp_11 = (1, 2, 3, 4, 5)
a, b, *rem = tp_11
print("a=",a,", b=",b,", rest=",tuple(rem))

