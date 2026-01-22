'''
22.Write a function to check if a string has all unique characters.
'''

def has_all_unique_chars(s1):
    is_unique_char=True
    for i in range(len(s1)):
        for j in range(i+1,len(s1)):
            if s1[i]==s1[j]:
                return False
    return True

print(has_all_unique_chars("abcdes"))

# Example
nums = [1, 2, 3, 2, 4, 2, 3, 3, 3]
print(most_frequent_element(nums))   # Output: 3