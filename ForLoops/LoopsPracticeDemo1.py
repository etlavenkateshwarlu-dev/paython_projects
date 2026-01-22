for i in range(1,10):
    if i % 2==0:
        print(f'even numbers :{i}')
print("otehr aprach===")

res=[i for i in range(1,10) if i%2==0]
print(res)

print("print odd numbers ===")

res=[i for i in range(1,10) if i%2!=0]
print(res)

print("while============")

i=1
while(i<=5):
    print(i)
    i+=1
print("print 5 to 1")
i=5
while(i>0):
    print(i)
    i=i-1

