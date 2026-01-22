

def removeDuplicatesFromtheList(list):
    freq={}
    nonduplicateList=[]
    for i in list:
        freq[i]=freq.get(i,0)+1

    print(freq)
    for key,value in freq.items():
        if(freq.get(key)==1):
            nonduplicateList.append(key)

    return nonduplicateList


def duplcateDeleion(list):
    unique_list=[]
    isDuplicate=False
    for i in range(len(list)):
        for j in range(len(unique_list)):
            if list[i]==unique_list[j]:
                isDuplicate=True
                break
        if not isDuplicate:
            unique_list.append(list[i])

    return  unique_list

def nonDuplicateUsingSet(list):
    return set(list)

#print(f'removeduplicatefrom the lits {removeDuplicatesFromtheList(["a","b","c","d","b","a"])}')
#print(f'removeduplicatefrom the lits {duplcateDeleion(["a","b","c","d","b","a"])}')
print(f'removeduplicatefrom the lits {nonDuplicateUsingSet(["a","b","c","d","b","a"])}')