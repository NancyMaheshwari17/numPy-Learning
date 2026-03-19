'''RE-SHAPING:- (row,columns) specify new shape
if dimensions match and number of elements are always same in re-shaping!

[one-D array into multi-dimensional array]
'''

import numpy as np

a = np.array([1,2,3,4,5,6])
print("Before: ",a)

b = a.reshape(2,3)

print("After: ",b)

'''NumPy does NOT create new data in memory
It just changes the way data is viewed (arranged)

Reality: What actually happened?

a → original data

b → just a new view of same data

👉 Data is NOT copied
👉 Memory is SHARED

If b is a view, then changes in b CAN affect a.
'''