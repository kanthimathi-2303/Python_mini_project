#!/usr/bin/env python3
#Functions
"""
29.Find the number of upper-case letters in the company name=MiraFra.
"""
def find_upper(name):
    count = 0
    for ch in name:
        if ch.isupper():
            count += 1
    return count

company = "MiraFra"
print(find_upper(company))

"""
30. Write a loop to print first 10 odd numbers.
Use a for loop over range.
The loop should generate and print the first 10 odd numbers starting from 1.
"""
def odd_no(n):
    x = [2*i + 1 for i in range(n)]
    return x
n = 10
odd = odd_no(n)
print(odd)

"""
31. Write a loop to print all the numbers between 1 and 10.
The loop should print numbers starting from 1 up to 10.
"""
def no(n):
    x = [i for i in range(1,n+1)]
    return x
n = 10
num = no(n)
print(num)

"""
32. Write a function to print first 'n' odd numbers.
The function should take an integer n as input and print the first n odd numbers.
"""
def odd_no(n):
    x = [2*i + 1 for i in range(n)]
    return x
n = 15
odd = odd_no(n)
print(odd)
"""
33. Write a function to check if a number is a prime.
The function should:
- Take an integer as input
- Return True if the number is prime
- Return False otherwise
"""
def is_prime(num):
    if num <= 1:
        return False
    
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    
    return True

print(is_prime(7))  
print(is_prime(10)) 

"""
34. Write a function to print first 'n' primes.
The function should:
- Take an integer n as input
- Use the previously defined prime checking function
- Print the first n prime numbers
"""
def is_prime(num):
    if num <= 1:
        return False
    
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    
    return True

def first_n_primes(n):
    count = 0
    num = 2
    primes = []
    
    while count < n:
        if is_prime(num):
            primes.append(num)
            count += 1
        num += 1
    
    return primes
n = 10
print(first_n_primes(n))

"""
35. Write a function to check if a string is a palindrome.
The function should:
- Take a string as input
- Return True if the string reads the same forward and backward
- Return False otherwise
"""
def palindrome(s):
    rev = s[::-1]
    if(s == rev):
        return True
    else:
        return False
print("mom is a palindrome?",palindrome("mom"))
print("hello is a palindrom?",palindrome("hello"))

"""
36. Write a function which converts the first letter of every word 
in a string to upper case.
Assume words are separated by exactly one space.
The function should return the modified string.
"""
def capitalize_words(s):
    words = s.split(" ")          
    capitalized = [word.capitalize() for word in words]
    return " ".join(capitalized)  

print(capitalize_words("hello world"))        
print(capitalize_words("python programming"))
"""
37. Write a function to print all the letters that appear in a given string 
along with their count.
- Use a dictionary to store letter counts.
Example:
Input: "hello"
Output: "h:1, e:1, l:2, o:1"
"""
def letter_count(s):
    dict = {}
    for i in s:
        if(i in dict.keys()):
            dict[i]+=1
        else:
            dict[i] =  1
    return dict

print("Letter count in dict",letter_count("hello"))

"""
38. Write a function which takes two strings str1 and str2 
and returns True if str1 is a substring of str2.
Return False otherwise.
"""
def is_substring(str1, str2):
    return str1 in str2

print(is_substring("cat", "concatenate"))  
print(is_substring("dog", "concatenate"))

"""
39. Write a function called count_vowels.
The function should:
- Take a string as input
- Return a dictionary where the keys are vowels (a, e, i, o, u)
- Values are the count of each vowel
- Ignore case.
Example:
Input: "Hello World"
Output: {'a': 0, 'e': 1, 'i': 0, 'o': 2, 'u': 0}
"""
def vowel_count(s):
    v = "aeiou"
    dict1 = {i: 0 for i in v}   
    
    for ch in s.lower():
        if ch in dict1:
            dict1[ch] += 1
            
    return dict1


print("Vowel count in dict:", vowel_count("Hello World"))
"""
40. Write a function called filter_multiples.
The function should:
- Take a list of numbers
- Return a new list containing numbers divisible by both 3 and 5.
"""
def filter_multiples(numbers):
    result = []
    for num in numbers:
        if num % 3 == 0 and num % 5 == 0:
            result.append(num)
    return result

print(filter_multiples([3, 5, 15, 30, 7, 45, 10]))
"""
41. Write a function called format_phone_number.
The function should:
- Take a string of 10 digits
- Validate that it contains exactly 10 digits
- Return formatted string "(XXX) XXX-XXXX"
- Return "Invalid input" if validation fails.
"""

def format_phone_number(s):
    if len(s) == 10 and s.isdigit():
        return f"({s[:3]}) {s[3:6]}-{s[6:]}"
    else:
        return "Invalid input"

print(format_phone_number("9876543210"))
print(format_phone_number("12345abcde"))

