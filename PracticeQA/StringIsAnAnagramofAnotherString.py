'''
13.Write a function to check if a string is an anagram of another string.
An anagram means:
Two strings have SAME characters with SAME count
but the order can be different.

Example:
"listen" and "silent" ✅ anagram
"race" and "care" ✅ anagram
"hello" and "world" ❌ not anagram
'''


def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return 'Not Anagram'

    for i in s1:
        count1 = 0
        count2 = 0
        ch = i
        for j in s1:
            if j == ch:
                count1 += 1
        for k in s2:
            if k == ch:
                count2 += 1

        if count1 != count2:
            return "Not Anagram"
    return "IS Anagram"


s1 = 'liswten'
s2 = 'silwent'
print(f'{is_anagram(s1, s2)}')
