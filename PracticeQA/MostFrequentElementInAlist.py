'''
23.Write a function that returns the most frequent element in a list.
# ✅ More Example Data Samples
samples = [
    [1, 1, 2, 2, 2, 3],                 # most frequent = 2
    [10, 20, 10, 30, 10, 40],            # most frequent = 10
    ["a", "b", "a", "c", "a", "b"],      # most frequent = "a"
    ["apple", "banana", "apple"],        # most frequent = "apple"
    [5, 5, 5, 5],                        # most frequent = 5
    [7, 8, 9],                           # all same freq -> returns first found max (7)
    [2, 3, 2, 3, 4, 3, 2, 2],             # most frequent = 2
    ["red", "blue", "red", "green", "red"], # most frequent = "red"
]

'''

def most_frequent_element(l1):
    freq_elements_dict={}
    for i in range(len(l1)):
        freq_elements_dict[l1[i]]=freq_elements_dict.get(l1[i],0)+1
    print(freq_elements_dict)
    max_value=0
    s1=''
    for key,value in freq_elements_dict.items():
        for i in freq_elements_dict.values():
            if value>i:
                max_value=value
                s1=str(key)+'->'+str(value)

    print(f'most_frequent_element  is :{s1}')


def most_frequent_element_approach2(nums):
    freq = {}

    # Count frequency
    for n in nums:
        if n in freq:
            freq[n] += 1
        else:
            freq[n] = 1

    # Find max frequency element
    most_frequent = None
    max_count = 0

    for key, value in freq.items():
        if value > max_count:
            max_count = value
            most_frequent = key

    return most_frequent

l1=[10, 20, 10, 30, 10, 40,40,40,40]
#most_frequent_element(l1)

print(most_frequent_element_approach2(l1))