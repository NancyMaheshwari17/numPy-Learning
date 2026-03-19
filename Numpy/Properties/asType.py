#-------Type casting---------

import numpy as np

a= np.array ([1.2,22.3,56.1])

print(a)

print(a.dtype)

# float to int
b= a.astype(int)

print(b)

print(b.dtype)