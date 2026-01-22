name="venkateshwarlu"
def reverString(name):
    rev=''
    for i in name:
        rev=i+rev
    return rev

def rversStringUsingSlice(name):
    return name[::-1]

def reversStringUsingWhileLoop(name):
    res=""
    n=len(name)-1
    while(n>=0):
        res=res+name[n]
        n=n-1
    return  res

print(reversStringUsingWhileLoop(name))

