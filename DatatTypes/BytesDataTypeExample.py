b1=[10,20,30]
by1=bytes(b1)
by1[0]=100
print(list(by1[0:2]))
print(type(by1))
x=[10,20,251,8]
a=bytes(x)
print(type(a))

'''
a=[19,20,10]
x=bytes(a)
print(type(x))
x[0]=10
print(x[0:1])
'''