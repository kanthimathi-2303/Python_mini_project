#!/usr/bin/env python3

#Complex strings
#11. Extract every nth character

s = "abcdefghij"
s_res = ""
for i in range(2,len(s),3):
    s_res = s_res + s[i]
print(s_res)


#12. Reverse words in a sentence without reversing letters
s1 = "hello world python"
l = s1.split(" ")
rev_l = l[::-1]
result = " ".join(rev_l)
print(result)
    
#13. Remove all vowels

s2 = "Hello World"
v = "aeiouAEIOU"
res = ""
for ch in s2:
    if ch in v:
        continue
    else:
        res = res + ch
print(res)

#14. Capitalize alternating characters
s3 = "hello"
res1 = ""
for i in range(len(s3)):
    if i % 2 == 0:
        res1 = res1 + s3[i].upper()
    else:
        res1 = res1 + s3[i]
print(res1)

#15. Extract numbers from alphanumeric string
s4 = "abc123def456"
res2 = ""
for i in range(len(s4)):
    if s4[i].isdigit():
        res2 = res2 + s4[i]
print(res2)

