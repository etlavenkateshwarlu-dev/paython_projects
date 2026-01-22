'''

31.Find the sum of all elements in a list of lists.
 ✅ Problem: Find the sum of all elements in a list of lists
# Example:
# [[1, 2, 3],
#  [4, 5],
#  [6]]
# Total sum = 1+2+3+4+5+6 = 21

'''

def sum_of_all_elements_in_a_list_of_lists(l1):
    final_sum=0
    for i in range(len(l1)):
        lists_sum=0
        for j in l1[i]:
            lists_sum=lists_sum+j
        final_sum=final_sum+lists_sum

    print(final_sum)


def sum_of_all_elements_in_a_list_of_lists_Aprach2(lists):
    total_sum=0
    for inner_list in lists:
        for num in inner_list:
            total_sum=num+total_sum;

    print(f'total sum is :{total_sum}')

l1=[[1, 2, 3],  [4, 5], [6]]
#sum_of_all_elements_in_a_list_of_lists(l1)
sum_of_all_elements_in_a_list_of_lists_Aprach2(l1)