import numpy as np

#creating a list of numbers using List 0 to 9
L = list(range(10))
#list comprehension by converting into str values
#[str(c) for c in L]

#while printing below line gives value as int
# [type(item) for item in L]
# for c in L:
#     print(type(c))

#creating arrays through numpy
#numpy arrays are heterogeneous - only one data type

#create array - np.zeros(array_size, dtype)
np.zeros(10,dtype='int')

#creating a 3 row x 5 column matrix
np.ones((3,5), dtype=float)

#creating a matrix with a predefined value
np.full((3,5),1.23)

#create an array with a set sequence
np.arange(0, 20, 2)

#create an array of even space between the given range of values
np.linspace(0, 1, 5)

#create a 3x3 array with mean 0 and standard deviation 1 in a given dimension
np.random.normal(0, 1, (3,3))

#create an identity matrix
np.eye(3)

#set a random seed
np.random.seed(0)

x1 = np.random.randint(10, size=6) #one dimension
x2 = np.random.randint(10, size=(3,4)) #two dimension
x3 = np.random.randint(10, size=(3,4,5)) #three dimension

# print("x3 ndim:", x3.ndim)
# print("x3 shape:", x3.shape)
# print("x3 size: ", x3.size)

x = np.arange(10)

x1,x2,x3 = np.split(x,[3,6])
print(x1,x2,x3)

# reshape((4,4)) converts the 1D array into a 4 rows × 4 columns matrix.
grid = np.arange(16).reshape((4,4))

# np.vsplit() means vertical split (row-wise split).
# The value [2] means:
# Split the matrix after row index 2
upper,lower = np.vsplit(grid,[2])
print (upper, lower)