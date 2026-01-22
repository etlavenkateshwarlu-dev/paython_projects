'''
26.Write a Python Program to Merge two dictionaries in Python.

'''

# ✅ Method 1: Using | (Python 3.9+)
d1 = {"a": 10, "b": 20}
d2 = {"c": 30, "b": 99}

d3=d1|d2
merge2={**d1,**d2}

d1_copy=d1.copy()
d1_copy.update(d2)
print(d1_copy)

