def find_duplicate_list(s1):
    duplicate = []
    for i in range(len(s1)):
        for j in range(i + 1, len(s1)):
            if s1[i] == s1[j]:
                alreday_pracent = False
                for k in duplicate:
                    if k == s1[i]:
                        alreday_pracent = True
                        break

                if not alreday_pracent:
                    duplicate.append(s1[i])

    return duplicate

print(f'find teh duplicate {find_duplicate_list([1,2,3,1,4,5,6,3,2])}')

print(f'find teh duplicate {find_duplicate_list(["a","b","c","d","e","a","b","c","m","d"])}')


