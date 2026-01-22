t1=(1,2,3,'a','b','c','d')
t1=('m','n','o','a','b','c','d')
tunnyTuble=("salary",123.8789)
res=''
for i in t1:
    res=i+res
print(res)

print(tunnyTuble*2)
print(t1+tunnyTuble)
#t1[0]='hi'
print(t1)
print(t1[1:4])
print(t1[-1:])
print(t1[:])