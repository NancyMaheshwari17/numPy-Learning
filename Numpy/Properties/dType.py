#--------Data Type---------

import numpy as np

a= np.array([1,2,3,4,5])   #output:- int64 --> All elements are integers (int → integer, 64 → 64-bit memory (can store large numbers))

b= np.array([1.0,"n",0])  #output:- <U32 --> It converts everything to ONE common type (It chooses string (Unicode))

'''< → Little-endian (internal memory format, ignore for now)

U → Unicode string

32 → Maximum 32 characters per element
'''

print(a.dtype)
print(b.dtype)