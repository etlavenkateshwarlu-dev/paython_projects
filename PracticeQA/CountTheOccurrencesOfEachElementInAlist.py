'''
16.Write a Python Program to Count the occurrences of each element in a list.

'''


def find_occurrences(l1):
    occ_dist = {}
    for i in l1:
        occ_dist[i] = occ_dist.get(i, 0) + 1

    return occ_dist


def find_occurrences_approach2(l1):
    already_list = []
    for i in range(len(l1)):
        count = 0
        for j in range(i, len(l1)):
            if l1[i] == l1[j]:
                count = count + 1

        if count > 1:
            for j in already_list:
                if l1[i] != already_list[j]:
                    print(f'{l1[i]} --> {count}')


list1 = [10, 20, 10, 30, 20, 10, 40, 40]
# print(f'{find_occurrences([10, 20, 10, 30, 20, 10, 40])}')

find_occurrences_approach2(list1)
