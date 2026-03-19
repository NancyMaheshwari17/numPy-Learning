#concatenate():- It is used to join two or more arrays along a specific axis [concatenate = combine arrays in a controlled direction]

#np.concatenate((array1, array2), axis=0)

import numpy as np

#in one-d
a = np.array([1,2,3])
b = np.array([4,5])

c = np.concatenate((a,b)) #by default axis=0
print("One-D array:-",c)


#in 2-d (row wise)
e = np.array([[1,2],
              [3,4]])

f = np.array([[5,6]])

g = np.concatenate((e,f), axis=0)
print("Two-D array(Row wise):-",g)

#in 2-d (column-wise)
h = np.array([[1,2],
              [3,4]])

i = np.array([[5],
              [6]])

j = np.concatenate((h,i), axis=1)
print("Two-D array(column wise):-",j)