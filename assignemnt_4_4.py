# Create a 5x5 array with numbers from 1 to 25
# Perform the following tasks:
# - Access the element at row 2, column 3
# - Extract the third row and second column
# - Slice a 3x3 sub-matrix from the center
# - Replace all values in the last row with 0
# - Change the first column to all -1


import numpy as np

# Create a 5x5 array with numbers from 1 to 25
arr_elem = np.arange(1, 26).reshape(5, 5)

#Access the element at row 2, column 3
row_elem_acc = arr_elem[1, 2]
print(f"Element at row 2, column 3:{row_elem_acc}" )

# - Extract the third row and second column
trd_rw = arr_elem[2]
scd_colm = arr_elem[:, 1]
print(f"Third row:{trd_rw}")
print(f"Second column:{scd_colm}" )

# - Slice a 3x3 sub-matrix from the center
sub_mtr = arr_elem[1:4, 1:4]
print(f"3x3 Center Sub-matrix:\n{sub_mtr}")

# replace with last row with 0's
# fist column with -1
arr_elem[-1] = 0
arr_elem[:, 0] = -1

print(f"replace values:\n{arr_elem}")