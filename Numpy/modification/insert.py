'''insert :- insert the specific value on the specific position!

np.insert(array, index, value, asix)
array - Og array
index - on which position
value - which value
asix - none(by-default row), 0(row), 1(column)
'''

import numpy as np

#insert in One-D array!
a=np.array([10,20,40,50])
print("Before insert: ",a)

b=np.insert(a, 2, 30, axis=0)
print("After: ",b)

#insert in 2-D array!
c=np.array([[1,2,3],[4,6,7]])
print("Before insert: ",c)

d=np.insert(c, 1, [9,8], axis=1)
print("After insert: ",d)

'''In a NumPy array:
All rows must have same number of elements
All columns must have same number of elements.

***NumPy inserts an entire row or column — not a single value***

 '''