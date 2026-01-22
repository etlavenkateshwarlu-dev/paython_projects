l1=[10,20,30,1,2,3]
barr1=bytearray(l1)
print(type(barr1))
print(barr1)
print(list(barr1))
print(list(barr1[0:3]))
barr1[0]=100
print(list(barr1))

for i in barr1:
    print(i)