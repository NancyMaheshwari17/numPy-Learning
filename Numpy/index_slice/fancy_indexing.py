#--------Accessing elements using a list of indexes (non-continuous). {Fancy Indexing}---------

import numpy as np

a = np.array([10, 20, 30, 40, 50])

print(a[[1, 2, 4]])   # [10, 30, 50]

import numpy as np

b = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(b[[0,2]]) #Picks row 0 and row 2

print(b[[0,2], [1,2]]) 

'''How?

(0,1) → 2

(2,2) → 9


'''

