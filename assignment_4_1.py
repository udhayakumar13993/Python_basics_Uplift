# Create the following arrays:

# 5. A 3x3 array with random integers between 10 and 50


import numpy as np
# 1. A 1D array of numbers from 0 to 9


single_dim = np.arange(1,10)

# 2. A 2D array of shape (3, 4) filled with zeros
two_dim = np.zeros((3,4))

# 3. A 3x3 identity matrix
identity_matrix = np.identity(3)

# 4. A 1D array of 10 equally spaced values between 1 and 100
equally_spaced_elem = np.linspace(1, 100, 10)

# 5. A 3x3 array with random integers between 10 and 50
radom_int = np.random.randint(10, 51, size=(3, 3))

print(f" single dimension array{single_dim}")
print(f"2D array shape with 0{two_dim}")
print(f"3X3 Identity Matrix{identity_matrix}")
print(f"1D array with equally spaced elements {equally_spaced_elem}")
print(f"3X3 random integers{equally_spaced_elem}")




