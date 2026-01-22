def find_the_sum_of_digits_of_a_number(num):
    sum=0
    while(num>0):
        lastNum=num%10
        sum=sum+lastNum
        num=num//10

    print(f'sum is {sum}')


find_the_sum_of_digits_of_a_number(123456)


