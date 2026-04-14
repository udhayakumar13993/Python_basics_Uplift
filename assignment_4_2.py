# Create a 3D array with shape (2, 3, 4) using random numbers
# Find and print:
# - Number of dimensions
# - Shape of the array
# - Total number of elements
# - Data type of elements
# - Size in bytes of each element
# - Total memory consumed by the array

import numpy as np

# array with a random numbers (2,3,4)

random_arr = np.random.rand(2,3,4)

# Number of dimensions
no_dim = random_arr.ndim
rand_shape = random_arr.shape
tot_elem = random_arr.size
arr_dtype = random_arr.dtype
size_of_elem = random_arr.itemsize
mem_elem = random_arr.nbytes

print(f"No of dimension{no_dim}")
print(f"Shape of random elements {rand_shape}")
print(f"Total no of elements {tot_elem}")
print(f"Data type of elements:{arr_dtype}")
print(f"Size of each element (bytes):{size_of_elem}")
print(f"Total memory consumed (bytes):{mem_elem}")
