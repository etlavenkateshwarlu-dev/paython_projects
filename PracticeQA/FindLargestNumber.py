def findLargestNumber(list):
    max=0
    for i in list:
        if i>max:
            max=i

    return max

def secoundMaxNumberFromList(list):
    max=0;
    secoundMaxNumber=0
    for i in list:
        if(i>max):
            max=i

    for i in list:
        if(i>secoundMaxNumber and i<max):
            secoundMaxNumber=i

    return secoundMaxNumber

print(f'the max number form given list is :{findLargestNumber([10,20,1,40,99,3])} ')
print(f'the min number form given list is :{secoundMaxNumberFromList([10,20,1,40,99,3])} ')

