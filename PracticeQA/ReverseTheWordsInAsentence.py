'''
21.Write a Python Program to Reverse the words in a sentence (word-level, not
character-level).
'''
def revers_words(words_list):
    reversed_word_list=[]
    for i in words_list:
        rev=''
        for j in i:
            rev=j+rev

        reversed_word_list.append(rev)

    print(f'revers of {words_list} is :{reversed_word_list}')

words_list=['hi','hello','how','are','you']
revers_words(words_list)

