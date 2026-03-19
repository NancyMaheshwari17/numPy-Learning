#------AGGREGATION FUNCTIONS------(summarise the data)

import numpy as np

#One-D array! [axis=0 only]
a = np.array([10,20,30])

print("Sum:",np.sum(a))
print("Mean:",np.mean(a))
print("Minimum:",np.min(a))
print("Maximum:",np.max(a))
print("Standard Deviation:",np.std(a))
print("Variance:",np.var(a))


#Two-D array! [axis=0 and axis=1]
b = np.array([[10,20,30],[1,2,3]])
print(np.sum(b, axis=0)) #✅ axis = 0 (↓ column-wise)
print(np.sum(b, axis=1)) #✅ axis = 1 (→ row-wise)


#Multi-D array! [axis=0 and axis=1 and axis=2]
c = np.array([
    [[10,20,30],[40,50,60]],
    [[1,2,3],[4,5,6]]
])

print(np.sum(c, axis=0)) #✅ axis = 0 (depth)
print(np.sum(c, axis=1)) #✅ axis = 1 (rows)
print(np.sum(c, axis=2)) #✅ axis = 2 (columns)