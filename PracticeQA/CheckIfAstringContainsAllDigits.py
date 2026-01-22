'''
32.Check if a string contains all digits.

'''

def is_string_contains_all_digits(s1):
    for ch in s1:
        if ch < '0' or ch > '9':
            return False

    return True

s1='123456a'
print(is_string_contains_all_digits(s1))
