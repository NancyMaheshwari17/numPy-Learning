#delete():- Used to remove elements from an array [np.delete(array, index, axis=None)]


import numpy as np

#One-D array
a = np.array([1,2,3,4])

b = np.delete(a, 2)
print("Delete Single element:-",b)

c = np.delete(a, [1,3])
print("Delete multiple array:-",c)


#Two-D array
d = np.array([[1,2],
              [3,4],
              [5,6]])

e = np.delete(d, 1, axis=0)
print("2D Array (Row Deletion):-",e)

f = np.delete(d, 0, axis=1)
print("2D Array (Column Deletion):-",f)


'''What does axis=None mean?
Ignore dimensions → treat array as 1D (flatten it)'''

import numpy as np

i = np.array([[1,2],
              [3,4]])

j = np.delete(i, 1, axis=None)
print("Flatten the array then Delete index 1:-",j)
