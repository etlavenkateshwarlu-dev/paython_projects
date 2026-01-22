'''
# ✅ Find intersection (common elements) between two lists
# (WITHOUT using predefined methods like set(), intersection())
list1 = [10, 20, 30, 40, 50, 20]
list2 = [30, 40, 60, 10, 10]
'''


def find_common_elements_2_list(l1, l2):
    common_list = []
    for i in range(len(list1)):
        for j in range(len(list2)):
            if list1[i] == list2[j]:
                common_list.append(list1[i])
                break

    return common_list

def find_common_elements_2_list_aproach2(l1, l2):
    common = []

    for i in range(len(list1)):
        for j in range(len(list2)):
            if list1[i] == list2[j]:

                # avoid duplicates in common list
                already_present = False
                for k in range(len(common)):
                    if common[k] == list1[i]:
                        already_present = True
                        break

                if not already_present:
                    common.append(list1[i])

    print("List1 :", list1)
    print("List2 :", list2)
    print("Common elements :", common)


list1 = [10, 20, 30, 40, 50, 20]
list2 = [30, 40, 60, 10, 10,50]
print(find_common_elements_2_list(list1, list2))
find_common_elements_2_list_aproach2(list1,list2)
