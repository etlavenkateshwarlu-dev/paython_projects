
for i in range(5):
    #print("*")
    for j in range(i+1):
        print("*", end=" ")
    print("")

#----------
print("====================")
for i in range(5):
    #print("*")
    for j in range(5):
        print("*", end=" ")
    print("")
print("====================")
n=5
for i in range(n):
    for j in range(n-i):
        print("*", end=" ")
    print("")
print("====================")

for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print("")

print("====================")

for i in range(n):
    for j in range(i+1):
        print(j+1,end="")
    print("")

print("====================")

def parent5(n):
    for i in range(n):
        for j in range(n-i):
            print(j+1,end="")
        print("")

def parent5(n):
    for i in range(n):
        for j in range(n-i):
            print(j+1,end="")
        print("")


def parent6(n):
    for i in range(n):
        if(i>n):
            
        for j in range(i+1):
            print("*",end="")
        print("")



parent6(5)

