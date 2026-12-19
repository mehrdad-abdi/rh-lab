import numpy as np
import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zero elements in the given array.

    Args:
    arr (list): A list of integers.

    Returns:
    float: The ratio of zeroes to non-zero elements.
    """
    non_zero_count = np.sum(arr != 0)
    zero_count = len(arr) - non_zero_count
    if zero_count == 0:
        return 0.0
    return zero_count / non_zero_count

# Test cases
print(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]))  # Expected output: 0.181818
print(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]))  # Expected output: 0.00
print(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]))  # Expected output: 0.00
