import numpy as np
arr = np.array([10,13,26,20])
print(np.sum(arr))
print(np.mean(arr))
print(np.max(arr))
print(np.min(arr))
print(np.sqrt(arr))

#indexing and slicing
arr = np.array([10,20,30,40,50])
print(arr[0])
print(arr[1:4])
print(arr[::-1]) #reverse the array
print(arr[:-1]) #we can also use negative indexing
arr1 = np.array([[1,2,3],[4,5,6]])
print(arr1[1,2])
print(arr1[1])

#arrange func
b = np.arange(0,10,2)
print(b)



