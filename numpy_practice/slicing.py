# using 2d arr
import numpy as np

arr = np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])
#array[start:end:step]
print(arr[0:3])
print("=========")
print(arr[1])
print("=========")
print(arr[0:4:2])
print("=========")
print(arr[::2])
print("=========")
print(arr[:, 2])
print("=========")
print(arr[0:3,0:3])