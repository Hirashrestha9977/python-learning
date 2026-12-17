import numpy as np

# M = np.array([[2, 0], [0, 3]])   # your stretch matrix
# v = np.array([1, 1])

# print(M @ v)     # expect [2 3]

# a = np.array([[1, 2, 3, 4], [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
# b = np.array([[1, 2, 3 , 4], [5,6,7,8], [1,2,3,4]])
# print(a.shape)

# create an array of zeros with the same shape as a

# new_array = np.zeros([5,3])
# range_array = np.arange(0,20,3)
linespace_array = np.linspace(0,7,5)
# print(new_array)
# print(range_array)
# print(linespace_array)
print(np.ones((3, 1)))
print(np.ones((1, 4)))
print(np.ones((3, 1)) + np.ones((1, 4)))