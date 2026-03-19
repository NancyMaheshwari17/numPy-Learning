'''FLATTENING:-

[multi-dimensional array (2D, 3D) into a 1D array]

flatten():-You want performance, You don’t care about modifying original data
Creates new copy ✅
Independent memory ✅
Changes in b → ❌ don’t affect a


ravel():-You want clean, independent data, void bugs
Returns view (same memory) ⚠️
Faster than flatten
Changes in b → ✅ affect a
'''

import numpy as np

a = np.array([[1,2,3],[4,5,6]])
print(a.flatten())
print(a.ravel())

#does not affecting og value
b = a.flatten()
b[0] = 100
print("Flattening:-",a)

#does affecting og value
b = a.ravel()
b[0] = 100
print("Ravel:-",a)

