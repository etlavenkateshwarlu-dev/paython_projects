def mergeTwoSortedList(list1,list2):
    mergeList=[]
    i=0
    j=0
    while i<len(list1) and j<len(list2):
        print(f'is is :{list1[i]} and j is : {list2[j]}' )
        if(list1[i]<=list2[j]):
            mergeList.append(list1[i])
            i=i+1
        else:
            mergeList.append(list2[j])
            j+=1

    while i < len(list1):
        mergeList.append(list1[i])
        i=i+1
    while j < len(list2):
        mergeList.append(list2[j])
        j=j+1

    print(f'i is {i} and j is {j}')
    print(f'mergeList {mergeList}')



list1=[1,2,3,9,10,12]
list2=[1,2,4,5,6,7,8,9,11]
mergeTwoSortedList(list1,list2)