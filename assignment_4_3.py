# Create a 1D array of numbers from 1 to 20
# Perform the following operations:
# - Access the first, last, and middle elements
# - Slice the array to get elements from index 5 to 15
# - Get all even numbers using slicing
# - Reverse the array using slicing

import numpy as np
# Create a 1D array of numbers from 1 to 20
arr_elem = np.arange(1,21)
first_elem = arr_elem[0]
last_elem = arr_elem[-1]
middle_elem= arr_elem[len(arr_elem) // 2]
print(f"first_element:{first_elem},last_element:{last_elem},middle_element:{middle_elem}")

# - Slice the array to get elements from index 5 to 15
print("Elements from index 5 to 15:", arr_elem[5:16])

#Get all even numbers using slicing
print("Even numbers:", arr_elem[1::2])

# Reverse the array using slicing
print("Reversed array:", arr_elem[::-1])