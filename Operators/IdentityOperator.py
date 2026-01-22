a=1
b=2
c=3
d=4
e=5

print(a*(b+c)*d)
print((a*b)+c*d)
a=25
b=25
print(f'{id(a)} and {id(b)}')
print(a is not b)
x=[1,2,3,4]
y=[1,2,3,4]

print(id(x) is id(y))

print(x == y)
