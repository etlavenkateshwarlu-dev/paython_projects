def pattren1(n):
    for i in range(n):
        for j in range(n):
            print(j+1, end=" ")
        print()

def pattren2(n):
    for i in range(n):
        for j in range(i+1):
            print("*", end=" ")
        print()


def pattren3(n):
    for i in range(n):
        for j in range(n-i):
            print("*", end=" ")
        print()

def pattren4(n):
    for i in range(n):
        for j in range(i,n):
            print("*", end=" ")
        print()

def pattren5(n):
    for i in range(n):
        for j in range(i,n):
            print(" ", end="")
        for j in range(i+1):
            print("*",end="")
        print()

def pattren5(n):
    for i in range(n):
        for j in range(i,n):
            print(" ", end="")
        for j in range(i+1):
            print("*",end="")
        print()

def pattren5(n):
    for i in range(n):
        for j in range(i+1):
            print(" ", end="")
        for j in range(i,n):
            print("*",end="")
        print()

def pattren6(n):
    for i in range(n):
        for j in range(i,n):
            print(" ", end="")
        for j in range(i):
            print("*",end="")
        for j in range(i+1):
            print("*",end="")
        print()

def pattren7(n):
    for i in range(n):
        for j in range(i+1):
            print(" ", end="")
        for j in range(i,n-1):
            print("*",end="")
        for j in range(i,n):
            print("*",end="")
        print()



def pattren8(n):
    for i in range(n-1):
        for j in range(i,n):
            print(" ", end="")
        for j in range(i):
            print("*",end="")
        for j in range(i+1):
            print("*",end="")
        print()
    for i in range(n):
        for j in range(i+1):
            print(" ", end="")
        for j in range(i,n-1):
            print("*",end="")
        for j in range(i,n):
            print("*",end="")
        print()

#pattren6(10)
pattren8(10)

