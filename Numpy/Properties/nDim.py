#---------Number of Dimensions----------

import numpy as np

a= np.array([1,2,3,4,5])
b= np.array([[1,2,3]
            ,[4,5,6]
            ,[6,7,8]])
c= np.array([
    [[1,2,3],[4,5,6],[6,7,8]],
    [[9,8,7],[6,5,4],[3,2,1]]
            ])


print("Number of Dimensions:",a.ndim)
print("Number of Dimensions:",b.ndim)
print("Number of Dimensions:",c.ndim)