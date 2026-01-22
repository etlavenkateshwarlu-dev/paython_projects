def countOccurrences(str):
    occDict={}
    for i in str:
            occDict[i]=occDict.get(i,0)+1
    return occDict

def countOccurences1(list,ele):
    count=0

    for i in list:
        if ele==i:
            count+=1

    return count;

def countOccurencesAprach2(l1,ele):
    print(l1.count(ele))



#print(f'count occurences {countOccurrences("banana is not my my banana")}')
#print(f'count occurences {countOccurences1([8,1,2,4,6,1,3,8,4,9,1],4)}')

print(countOccurencesAprach2([8,1,2,4,6,1,3,8,4,9,1],4))