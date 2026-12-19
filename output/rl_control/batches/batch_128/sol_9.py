import numpy as np

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.

    Args:
    arr (list or np.ndarray): The input array.

    Returns:
    float: The ratio of zeroes to non-zeroes.
    """
    total_zeros = np.sum(arr == 0)
    total_non_zeros = np.sum(arr != 0)
    if total_non_zeros == 0:
        return 0.0  # To avoid division by zero
    return total_zeros / total_non_zeros

# Test cases
print(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]))  # Expected output: 0.181818
print(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]))  # Expected output: 0.00
print(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]))  # Expected output: 0.00
