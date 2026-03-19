#------all the values are "zero" by default---------

import numpy as np

a = np.zeros(4)  # in (4)--> shape {one row with 4 elements}
print(a)


#------all the values are "One" by default---------

b = np.ones(2)  # in (2)--> shape {one row with 2 elements}
print(b)


#------all the values are "specific number" by default---------

c = np.full((2,3),7)  # in (2,3)--> shape {Two rows and three columns} specific value ->7
print(c)


#------all the values are "sequence of series" by default---------

d = np.arange(1,10,1)  # (start, stop{exclude}, jump)
print(d)
