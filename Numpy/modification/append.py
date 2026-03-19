#append:- add the value at the end!! np.append(in which array, elements)

import numpy as np

#one-D array
a=np.array([10,20,30])
b=np.append(a, [40,50,60])

print(b)

#two-D array
c=np.array([[1,2],[4,5]])

d=np.append(c, [[3],[6]], axis=1)

print(d)


'''3 Key Differences: append() vs insert()

1. 📍 Position Control
append() → Adds data only at the end
insert() → Adds data at a specific index (any position)

2. 🎯 Flexibility in Placement
append() → No control over placement ❌
insert() → Full control (before, middle, anywhere) ✅

3. 🧠 Use Case
append() → When you just want to extend data
insert() → When you need precise placement of data

***append() → can flatten accidentally ❌***'''