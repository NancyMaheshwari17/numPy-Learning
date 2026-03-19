#------Extracting a continuous portion of data using indexes. (Slicing)-------- [Start,Stop,Step]

import numpy as np

a = np.array([10,20,30,40,50])
print(a[1:4]) # index 1 to 3
print(a[:3]) #index 0 to 2
print(a[::2]) #every second element
print(a[::-1]) #reverse element ()

'''When step is negative (-1):

start = last index

end = before first index

So it becomes:

a[len(a)-1 : -1 : -1]

Output: [4,-1,-1]
'''

import numpy as np

b = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(b[0:2, 1:3])

'''#a[row_start:row_end , col_start:col_end]output :- [[2 3]
          [5 6]]'''

