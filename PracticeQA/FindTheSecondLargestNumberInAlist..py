def find_secund_largest_number(list1):

    lartgest=0
    secoun_larget=0
    for num in list1:
        if num>lartgest:
            secoun_larget=lartgest
            lartgest=num

    #print(lartgest)
    for num in list1:
        if num >secoun_larget and num < lartgest:
            secoun_larget=num

    print(secoun_larget)


list1=[10,2,100,20,50,45,90]
find_secund_largest_number(list1)
