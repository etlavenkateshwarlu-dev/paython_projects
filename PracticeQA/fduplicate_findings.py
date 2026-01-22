def findTheDuplicatesFromtheList(list):
    dict={}
    for i in list:
        dict[i]=dict.get(i,0)+1

    return dict

print(f'numberof duplicates from list is : {findTheDuplicatesFromtheList(["hi","hello","hi","i","am","i"])}')