def pattren1(n):
    for i in range(n):
        for j in range(i+1):
            print("*",end=" ")
        print()


def pattren2(n):
    for i in range(n):
        for j in range(n):
            print("*",end=" ")
        print()

def pattren3(n):
    for i in range(n):
        for j in range(i+1):
            print(str(i+1),end=" ")
        print()


def pattren4(n):
    for i in range(n):
        for j in range(i,n):
            print(" ",end="")
        for j in range(i):
            print("*",end="")
        for j in range(i+1):
            print("*",end="")
        print()
pattren4(6)