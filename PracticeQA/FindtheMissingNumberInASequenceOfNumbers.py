# 1) Missing number from 1 to n (ONLY one number missing)
# Example: 1..7 but missing 5
def missing_number(list1):
    num=list1[-1]
    total_sum=0
    list_sum=0
    for i in range(num+1):
        total_sum=total_sum+i

    for i in list1:
        list_sum=list_sum+i


    print(f'total_sum is {total_sum} and list_sum is {list_sum}')
    print(f'missing number is sequence is {total_sum-list_sum}')

nums1 = [1, 2, 3, 4, 6, 7]
missing_number(nums1)