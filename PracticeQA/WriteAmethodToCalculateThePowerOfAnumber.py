'''# ✅ What is "Power of a Number" ?

Power means:
base^exponent  (base raised to exponent)
Example:
2^3 = 2 * 2 * 2 = 8
5^2 = 5 * 5 = 25
10^0 = 1
So, power of a number means multiplying the base by itself exponent times.
'''

def power(base,exponent):
    res=1;
    for i in range(exponent):
        res=res*base

    print(f'{base} ^ {exponent} is {res}')


power(5,2)
