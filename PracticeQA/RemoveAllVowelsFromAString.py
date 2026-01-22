'''
17.Write a Python Program to Remove all vowels from a string.
'''


def remove_vowels_from_string(s):
    s1=s.lower()
    vowels_list = ['a', 'e', 'i', 'o', 'u']
    with_out_vowels_s1 = ''
    for i in range(len(vowels_list)):
        for j in range(len(s1)):
            if vowels_list[i] != s1[j]:
                with_out_vowels_s1 = with_out_vowels_s1 + s1[j]

        s1=with_out_vowels_s1
        if i < len(vowels_list)-1:
            with_out_vowels_s1=""

    return with_out_vowels_s1

def remove_vowels_from_string_aprache2(s):
    result = ""

    for i in range(len(s)):
        ch = s[i]

        # check vowel (both small and capital)
        if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' or \
                ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U':
            continue  # skip vowels
        else:
            result = result + ch

    print("String without vowels:", result)

s1 = 'venkateshwarlu'
print(remove_vowels_from_string(s1))

