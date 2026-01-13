import numpy as np
arr=([[5,6,7],[2,3,4]])
transpose=np.transpose(arr)
copied_matrix=np.copy(arr)
copied_matrix[0]=100
print("original matrix",arr)
print("transpose=",transpose)
print("copied matrix=",copied_matrix)
