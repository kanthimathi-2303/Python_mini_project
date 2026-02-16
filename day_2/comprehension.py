#!/usr/bin/env python3
#LIST COMPREHENSION
'''1.	Give a list of integers, create a new list containing only the even numbers 
a.	   Input: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 
b.	   Expected output: [2, 4, 6, 8, 10] '''

no = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_no  = [x for x in no if x %2 == 0]
print(even_no)

'''2.	Given a list of strings, create a new list with only the strings that start with a vowel 
a.	   Input: ["apple", "banana", "orange", "pear", "egg"] 
b.	   Expected output: ["apple", "orange", "egg"] 
'''

str_list = ["apple", "banana", "orange", "pear", "egg"]
vowel = [x for x in str_list if x[0] in 'aeiouAEIOU']
print(vowel)

'''3.	Given a list of words, create a new list containing the length of each word 
a.	   Input: ["python", "list", "comprehension"] 
b.	   Expected output: [6, 4, 13] 
'''

w = ["python", "list", "comprehension"]
l = [len(x) for x in w]
print(l) 

'''4.	Given a list of numbers, create a new list with each number squared 
a.	   Input: [1, 2, 3, 4, 5] 
b.	   Expected output: [1, 4, 9, 16, 25] 
'''
num = [1, 2, 3, 4, 5]
sq = [x**2 for x in num]
print(sq)

'''5.	Given a list of names, create a new list with only names longer than 5 characters 
a.	   Input: ["Bob", "Alice", "Charlie", "Dan", "Elizabeth"] 
b.	   Expected output: ["Charlie", "Elizabeth"] 
'''
name = ["Bob", "Alice", "Charlie", "Dan", "Elizabeth"]
long = [x for x in name if len(x) > 5]
print(long)

'''
6.	Given a list of temperatures in Fahrenheit, convert each to Celsius 
a.	   Input: [32, 50, 68, 86, 104] 
b.	   Expected output: [0, 10, 20, 30, 40] 
'''
f = [32, 50, 68, 86, 104]
c = [(x-32)*(5/9) for x in f]
print(c)

'''
7.	Given a list of strings, create a new list with each string in uppercase 
a.	   Input: ["hello", "world", "python"] 
b.	   Expected output: ["HELLO", "WORLD", "PYTHON"] 
'''
lower_case = ["hello", "world", "python"]
upper_case = [x.upper() for x in lower_case]
print(upper_case)

'''
8.	Given a list of numbers, create a new list containing only numbers greater than 10 
a.	   Input: [5, 10, 15, 20, 25] 
b.	   Expected output: [15, 20, 25] 
'''
no_1 = [5, 10, 15, 20, 25]
more_10 = [x for x in no_1 if x > 10]
print(more_10)

'''
9.	Given a list of file names, create a new list containing only .txt files 
a.	   Input: ["doc.pdf", "note.txt", "image.jpg", "book.txt"] 
b.	   Expected output: ["note.txt", "book.txt"] 
'''
inp = ["doc.pdf", "note.txt", "image.jpg", "book.txt"]
txt_files = [x for x in inp if x.endswith('.txt')]
print(txt_files)

'''
10.	Given a list of prices, create a new list with 10% discount applied to each price 
a.	    Input: [100, 200, 300, 400, 500] 
b.	    Expected output: [90, 180, 270, 360, 450] 
'''
prices = [100, 200, 300, 400, 500]
dis = [x - (x * 10/100) for x in prices]
print(dis)

'''
11.	write a list comprehension which gives a list of perfect numbers in 1 to 100 
'''
x = [ n for n in range(1,101) if sum(i for i in range(1, n) if n % i == 0) == n]
print(x)

'''
12.	Sort the following list of numbers in ascending order: [64, 34, 25, 12, 22, 11, 90]
'''
lst = [64, 34, 25, 12, 22, 11, 90]
s = [x for x in sorted(lst)]
print(s)

'''
13.	Sort the following list of words alphabetically: ['banana', 'apple', 'cherry', 'date'] 
'''
str_list = ['banana', 'apple', 'cherry', 'date']
s = [x for x in sorted(str_list)]
print(s)

'''
14.	Length-based Sorting Sort the following words by length (shortest first): ['python', 'is', 'awesome', 'and', 'powerful'] 
'''
len_s = ['python', 'is', 'awesome', 'and', 'powerful']
s = [x for x in sorted(len_s, key=len)]
print(s)

'''
15.	Case-insensitive Sorting Sort the following words case-insensitively: ['Apple', 'banana', 'Cherry', 'date'] 
'''
str_list= ['Apple', 'banana', 'Cherry', 'date']
s = [x for x in sorted(str_list, key=str.lower)]
print(s)

'''
16.	 Sort the following list of tuples by the second element (ascending), then by the first element (descending): [(1, 3), (2, 1), (3, 2), (1, 1), (2, 3)] 
'''
tuples_list = [(1, 3), (2, 1), (3, 2), (1, 1), (2, 3)]
sorted_list = [ (a, b) for (a, b) in sorted(tuples_list, key=lambda x: (x[1], -x[0])) ]
print(sorted_list)

'''
17.	Dictionary Sorting Sort the following list of dictionaries by 'age' (ascending), then by 'name' (alphabetically): 
people = [ 
    {'name': 'Alice', 'age': 25, 'city': 'New York'}, 
    {'name': 'Bob', 'age': 30, 'city': 'Boston'}, 
    {'name': 'Charlie', 'age': 25, 'city': 'Chicago'}, 
    {'name': 'David', 'age': 30, 'city': 'Boston'} 
]
'''
dict_list = [
    {'name': 'Alice', 'age': 25, 'city': 'New York'},
    {'name': 'Bob', 'age': 30, 'city': 'Boston'},
    {'name': 'Charlie', 'age': 25, 'city': 'Chicago'},
    {'name': 'David', 'age': 30, 'city': 'Boston'}
]
sorted_dict = [x for x in sorted(dict_list,key=lambda x: (x['age'],x['name']))]
print(sorted_dict)

'''
18.	Sort the following list of strings by the number of vowels (ascending): ['python', 'programming', 'language', 'awesome'] 
'''
strings = [  'language', 'programming','python', 'awesome']
sorted_s = [x for x in sorted(strings, key=lambda s: sum(1 for c in s if c in 'aeiouAEIOU'))] 
print(sorted_s)

'''
19.	Reverse Sorting Sort the following list in descending order: [5, 2, 8, 1, 9, 3, 7, 4, 6] 
'''
lst1 = [5, 2, 8, 1, 9, 3, 7, 4, 6]
s = [x for x in sorted(lst1,reverse=True)]
print(s)

'''
20.	Tuple Sorting Sort the following list of tuples by rating (descending), year (ascending), then title (alphabetically): 
[('The Great Gatsby', 'F. Scott Fitzgerald', 1925, 4.2), ('1984', 'George Orwell', 1949, 4.5), ('To Kill a Mockingbird', 'Harper Lee', 1960, 4.3)] 
'''
tup = [('The Great Gatsby', 'F. Scott Fitzgerald', 1925, 4.2), ('1984', 'George Orwell', 1949, 4.5), ('To Kill a Mockingbird', 'Harper Lee', 1960, 4.3)]
sorted_tup = [x for x in sorted(tup,key=lambda x: (-x[3], x[2], x[0]))]
print(sorted_tup)
