'''
remove the punctuation marks from a string
text = "Hello, World!! Welcome to Python... #1"
Input: Hello, World! → Output: Hello World
Input: Python is #1!!! → Output: Python is 1
'''

def remove_punctuation_markd(s):
    removed_pinch_mark_string=''
    punctuation = "!@#$%^&*()_+-={}[]|\\:;\"'<>,.?/~`"
    for ch in s:
        if ch not in punctuation:
            removed_pinch_mark_string=removed_pinch_mark_string+ch

    print(removed_pinch_mark_string)

s1='@#hello@#$!'
remove_punctuation_markd(s1)