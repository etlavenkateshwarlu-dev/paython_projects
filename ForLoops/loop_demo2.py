for i in 'PYTHON':
    print(i)

l1=[1,2,3,4,5,6]
s=0
for i in l1:
    s=s+i
print(s)


l1=[1,2,3,4,5,6]
s=1
for i in l1:
    print(i ** 2)

print("=============")

l1=[1,2,3,4,5]
b=[i**2 for i in l1]
print(b)
print("==========>")
res=[i**2 for i in l1 if i%2==0]
print(res)


