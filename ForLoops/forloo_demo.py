for i in range(10):
    print(i)
print("==============")
for i in range(1,10,2):
    print(i)

for i in range(10,-2,-1):
    print(i)

print("skip even numbers ")

for i in range(1,10):
    if(i%2==0):
        continue
    print(i)

print("pass empty ")
for i in range(5):
    if(i==2):
        pass
    print(i)

print("print co orinates ")

for i in range(1,4):
    for j in range(1,4):
        print(f'{i,j}')

print("Print table from 1 to 5")
for i in range(1,6):
    for j in range(1,6):
        print(f'{i} * {j} = {i*j}')
    print("===========")

print("Right triangle stars")
for i in range(1,6):
    print("*" * i )
print("Left triangle stars")
for i in range(10,0,-1):
    print(i * "*")

print("Number triangle ")
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print("")
print("Revers Number triangle ")
for i in range(6,1,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print("")

print("Find maximum")
l1=[10,99,20,5,22]
max=l1[0]
for i in l1:
    if(i>max):
        max=i

print(f'max number is :{max}')

d={10:'1','b':2,'c':3}
print(f'res {d.get(11,0)}')

ch='banana'
freq={}
for i in ch:
    freq[i]=freq.get(i,0)+1
print(freq)

l1=["hi","hello","hi","i","am","i"]
freq={}
for i in l1:
    freq[i]=freq.get(i,0)+1
print(freq)

print("Reverse a string using loop")

s="banana"
res=""
for i in s:
    res=i+res
print(res)

print("Remove duplicates without set")
nums = [1,2,2,3,3,4]
unique=[]

for i in nums:
    if i not in unique:
        unique.append(i)
print(unique)

freq={}
for i in nums:
    freq[i]=freq.get(i,0)+1
print(freq)


l1=[10,20,49,3,7,90]
a=b=0
for i in l1:
    if(i>a):
        a=i
for j in l1:
    if(j>b and j<a):
        b=j

print(b)
