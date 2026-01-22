def find_common_words(list1,list2):
    common_list=[]
    i=0
    j=0
    for i in list1:
        for j in list2:
            if i == j:
                alreday_exist = False
                for k in common_list:
                    if k==i:
                        alreday_exist=True
                        break
                if not alreday_exist:
                    common_list.append(i)

    print(common_list)


list1=[1,2,3,9,10,11,12,2]
list2=[1,2,4,5,6,7,8,9,11,2]
find_common_words(list1,list2)
