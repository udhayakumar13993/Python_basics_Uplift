# Create a 1D array of 15 random integers between 1 and 50
# Perform the following:
# - Select elements at indices [1, 3, 5, 7]
# - Find all elements greater than 25
# - Replace all values less than 10 with 10
# - Count how many values are between 20 and 40 (inclusive)
# - Extract only the odd numbers from the array


import numpy as np

arr_elem = np.random.randint(1, 51, 15)

# indicies at [1,3,5,7]
print("indicies at [1,3,5,7]:",arr_elem[[1, 3, 5, 7]])

#greater than 25

print("greater than 25:",arr_elem[arr_elem>25])

# replace <10 with 10

arr_elem[arr_elem < 10] = 10
print("elements less than 10:",arr_elem)

# - Count how many values are between 20 and 40 (inclusive)

count = np.sum((arr_elem >= 20) & (arr_elem <= 40))
print("count of elements between 20 & 40:",count)

# - Extract only the odd numbers from the array
print("odd numbers:",arr_elem[arr_elem%2!=0])

