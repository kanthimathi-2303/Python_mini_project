#!/usr/bin/env python3

'''
1.	Write a function which takes a filename and a number 'n' as arguments and prints the last 'n' lines 
of the file to the screen. This is similar to the function tail on linux.
'''
def func(filename, n):
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
        for line in lines[-n:]:
            print(line, end='')

    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print("An error occurred:", e)
func("example.txt", 5)

'''
2.	Write a function which takes two filenames as argument, reads the first file, 
changes the first letter of each word to uppercase and prints to the second file.
'''
def func1(file1, file2):
    try:
        with open(file1, 'r') as f:
            content = f.read()

        modified_content = content.title()
        
        with open(file2, 'w') as f:
            f.write(modified_content)
        
        print("Content successfully written to", file2)

    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print("An error occurred:", e)

func1("file1.txt", "file2.txt")

'''
3.	Write a function which takes two strings str1 and str2 and returns true if str1 is a substring of str2. false otherwise
'''
def is_substring(str1, str2):
    return str1 in str2

print(is_substring("cat", "concatenate"))  
print(is_substring("dog", "concatenate"))

'''
4.	 Write a fn. that takes a filename and 'n' and finds the number of words with 'n' characters. Assume one word per line.
'''
def no_words(f1, n):
    count = 0
    with open(f1, 'r') as file:
        for line in file:
            word = line.strip()  
            if len(word) == n:
                count += 1
    return count

try:
    c = no_words("file3.txt", 2)
    print(c)
except FileNotFoundError:
    print("File not found")

'''
5.	Write a fn. that takes a filename and 'n' and finds the number of words with 'n' characters. Assume one or more words per line
'''
def no_words(f1, n):
    count = 0
    with open(f1, 'r') as file:
        for line in file:
            words = line.split()
            for word in words:
                if len(word.strip('.,!?')) == n:
                    count += 1
    return count

try:
    c = no_words("file1.txt", 2)
    print(c)
except FileNotFoundError:
    print("File not found")

'''
6.	 Write a fn. that takes a filename and 'n' and finds the number of sentences with 'n' words. 
'''
def no_sentences(f1, n):
    count = 0
    with open(f1, 'r') as file:
        text = file.read()
        sentences = text.split('.')  

        for s in sentences:
            words = s.split()
            if len(words) == n:
                count += 1
    return count

try:
    c = no_sentences("example.txt", 10)
    print(c)
except FileNotFoundError:
    print("File not found")

'''
7.	Create the string in the words1.txt file, find all strings of length 5
'''
def find_len5_words(f1):
    result = []
    with open(f1, 'r') as file:
        for line in file:
            words = line.split()
            for word in words:
                if len(word.strip('.,!?')) == 5:
                    result.append(word.strip('.,!?'))
    return result

try:
    words5 = find_len5_words("words1.txt")
    print(words5)
except FileNotFoundError:
    print("File not found")

'''
8.	 Create the string in the words1.txt file, find all strings which end with a vowel 
'''
def find_v(f1):
    result = []
    vowel = "aeiouAEIOU"
    with open(f1, 'r') as file:
        for line in file:
            words = line.split()
            for word in words:
                if word[-1] in vowel:
                    result.append(word.strip('.,!?'))
    return result

try:
    words5 = find_v("words1.txt")
    print(words5)
except FileNotFoundError:
    print("File not found")
'''
9.	Create the string in the words1.txt file, find all strings have 3 non-vowels together like "cdg", or "xyz". 
'''
def find_non_v(f2):
    result = []
    vowels = "aeiouAEIOU"

    with open(f2, 'r') as file:
        for line in file:
            words = line.split()
            for word in words:
                clean_word = word.strip('.,!?')

                for i in range(len(clean_word) - 2):
                    if (clean_word[i] not in vowels and
                        clean_word[i+1] not in vowels and
                        clean_word[i+2] not in vowels):
                        result.append(clean_word)
                        break 

    return result
try:
    words6 = find_v("words1.txt")
    print("words with non vouvels together",words6)
except FileNotFoundError:
    print("File not found")
'''
10.	In the words1.txt file, split all strings on vowels
'''
def split_on_vowels(filename):
    vowels = "aeiouAEIOU"
    result = []

    with open(filename, 'r') as file:
        for line in file:
            words = line.split()
            for word in words:
                parts = []
                current = ""

                for ch in word:
                    if ch in vowels:
                        parts.append(current)
                        current = ""
                    else:
                        current += ch

                parts.append(current) 
                result.append(parts)

    return result
try:
    words7 = split_on_vowels("words1.txt")
    print("split on vowel",words7)
except FileNotFoundError:
    print("File not found")

'''
11.	In the words1.txt file, find the number of strings with start with 'A' and end in a vowel
'''
def find_v_a(f1):
    result = []
    vowel = "aeiouAEIOU"
    with open(f1, 'r') as file:
        for line in file:
            words = line.split()
            for word in words:
                if (word[-1] in vowel) & (word[0].upper() == "A" ):
                    result.append(word.strip('.,!?'))
    return result

try:
    words8 = find_v_a("words1.txt")
    print("start with A and end with vowel:",words8)
except FileNotFoundError:
    print("File not found")
'''
12.	In the words1.txt file, replace all vowels with an '_' and write out to another file 
'''
def replace_vowels(input_file, output_file):
    vowels = "aeiouAEIOU"

    with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
        for line in infile:
            new_line = ""
            for ch in line:
                if ch in vowels:
                    new_line += "_"
                else:
                    new_line += ch
            outfile.write(new_line)
try:
    replace_vowels("words1.txt","output.txt")
except FileNotFoundError:
    print("File not found")
'''
13.	In the words1.txt file, replace all occurences of two or more consecutive vowels by an '_'
'''
def replace_multi_vowels(input_file, output_file):
    vowels = "aeiouAEIOU"

    with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
        for line in infile:
            new_line = ""
            i = 0

            while i < len(line):
                if line[i] in vowels:
                    count = 1
                    while i + count < len(line) and line[i + count] in vowels:
                        count += 1

                    if count >= 2:
                        new_line += "_"
                    else:
                        new_line += line[i]

                    i += count
                else:
                    new_line += line[i]
                    i += 1

            outfile.write(new_line)
try:
    replace_multi_vowels("words1.txt","output13.txt")
except FileNotFoundError:
    print("File not found")
'''
14.	Write code to sort the lines of the file words1.txt by first by length and then by number of vowels in the word. Write the sorted lines to a file called prob1.out
'''
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


def sort_lines(input_file, output_file):
    with open(input_file, 'r') as infile:
        lines = infile.readlines()
    lines = [line.rstrip('\n') for line in lines]

    # Sort by length first, then by vowel count
    lines.sort(key=lambda x: (len(x), count_vowels(x)))

    with open(output_file, 'w') as outfile:
        for line in lines:
            outfile.write(line + '\n')
try:
    replace_multi_vowels("words1.txt","output14.txt")
except FileNotFoundError:
    print("File not found")

