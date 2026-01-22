def isPalandum(input):
    rev=input[::-1]
    print(rev)
    if input == input[::-1]:
        return True

def isPalandum1(input):
    rev=''
    for i in input:
        rev=i+rev
    print(rev)
    if input == rev:
        return True


print(f'is the given value is plalandrum ? {isPalandum1("141")}')