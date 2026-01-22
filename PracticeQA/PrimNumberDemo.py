# Prime Number Program in Python
# Prime number = a number greater than 1 which has only 2 factors: 1 and itself
# ❌ No, Odd numbers and Prime numbers are NOT the same.

# ✅ Odd Number:
# Any number that is NOT divisible by 2
# Examples: 1, 3, 5, 7, 9, 11, 15 ...

# ✅ Prime Number:
# A number greater than 1 that has only 2 factors: 1 and itself
# Examples: 2, 3, 5, 7, 11, 13 ...

# ✅ Key Points:
# 1) All prime numbers are NOT odd (because 2 is prime but even)
# 2) All odd numbers are NOT prime (example: 9, 15 are odd but not prime)

# Example:
# 9 is odd ✅ but not prime ❌ (9 = 3 * 3)
# 2 is prime ✅ but not odd ❌ (it's even)

def primeNumber(n):
    isPrimeNumber=True
    if(n<=1):
        print(f'{n} not a prime number')
    if n%2==0:
        isPrimeNumber=False

    if isPrimeNumber:
        print(f'{n} is  a prime number')
    else:
        print(f'{n} is not a prime number')


primeNumber(3)

