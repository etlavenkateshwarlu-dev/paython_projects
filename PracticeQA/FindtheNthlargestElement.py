'''
19.Write a Python Program to Find the nth largest element in a list
nums = [10, 50, 20, 40, 60, 30]
'''


def find_nth_largest_number(l1, n):
    # remove duplicates
    unique_list = []
    for i in range(len(l1)):
        for j in range(len(l1)):
            if l1[i] == l1[j]:
                break
            else:
                unique_list.append(l1[i])

    max = 0
    new_flist = []
    for _ in range(n):
        for i in range(len(unique_list) - 1):
            if unique_list[i] >= unique_list[i + 1]:
                max = unique_list[i]

        for j in range(len(unique_list) - 1):
            if unique_list[j] != max:
                new_list.append(unique_list[j])

        unique_list = new_list

    print(f'{n} largest number is {max}')


nums = [10, 10, 50, 20, 40, 60, 30]
n = 10
find_nth_largest_number(nums, 4)
