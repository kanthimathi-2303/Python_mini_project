#!/usr/bin/env python3

#STRINGS

#1. Convert to uppercase

s1 = "hello"
print(s1.upper())

#2. Convert to lowercase

s2 = "WORLD"
print(s2.lower())

#3. Replace substring

s3 = "hello world"
print(s3.replace("world","Python"))

#4. Get substring from index 2 to 7

s4 = "Hello World"
print(s4[2:8])

#5. Check if string starts with

s5 = "Python"
print(s5.startswith("Py"))

#6. Check if string ends with

s6 = "Python"
print(s6.endswith("on"))

#7. Split string by space

s7 = "hello world python"
print(s7.split())

#8. Join list with separator

lst = ['a','b','c']
print("-".join(lst))

#9. Count occurrences of character

s9 = "hello"
print(s9.count('l'))

#10. Remove leading/trailing spaces

s10 = " hello "
print(s10.strip())

