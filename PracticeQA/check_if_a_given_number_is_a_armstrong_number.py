"""
An Armstrong number is a number where:
(sum of each digit raised to the power of total digits) == the number itself

Example 1: 153 (3 digits)
1^3 + 5^3 + 3^3
= 1 + 125 + 27
= 153 ✅ (So 153 is an Armstrong number)

Example 2: 9474 (4 digits)
9^4 + 4^4 + 7^4 + 4^4
= 6561 + 256 + 2401 + 256
= 9474 ✅
"""


def power(num, exp):
    result = 1
    for _ in range(exp):
        result = result * num
    return result


def armstrong_number(number):
    length = len(number)
    sum1 = 0
    for i in number:
        d = int(i)
        sum1 = sum1 + power(d, length)

    print(f'{number} and {sum1}')
    if int(number) == sum1:
        return True


number = '153'
print(armstrong_number(number))
