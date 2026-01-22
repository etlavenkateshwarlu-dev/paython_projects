def pattren1(n):
    for i in range(n):
        for j in range(i+1):
            print("1",end="")
        print()

def pattren2(n):
    for i in range(n):
        for j in range(i,n):
            print("1",end="")
        print()

def pattren3(n):
    p1=1
    for i in range(n):
        for j in range(i,n):
            print(str(i+1),end="")
        print()

def pattren4(n):
    p=1
    for i in range(n):
        for j in range(i+1):
            print(p,end="")
        p+=1
        print()

def pattren4(n):
    p=0
    for i in range(n):
        for j in range(i+1):
            print(p,end="")
        p+=2
        print()

def pattren4(n):
    for i in range(n):
        for j in range(i+1):
            if(i%2==0):
                print('1',end="")
            else:
                print('2',end="")
        print()

pattren4(6)