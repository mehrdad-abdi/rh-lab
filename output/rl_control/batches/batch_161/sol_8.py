import numpy as np

def zero_count(arr):
    non_zero_count = np.count_nonzero(arr)
    zero_count = np.count_nonzero(arr == 0)
    return zero_count / non_zero_count if non_zero_count > 0 else 0

# Test cases
print(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]))  # Expected output: 0.181818
print(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]))  # Expected output: 0.00
print(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]))  # Expected output: 0.00
