import numpy as np
from scipy import stats

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in the given array.
    
    Parameters:
    arr (list of int): The input array of integers.
    
    Returns:
    float: The ratio of zeroes to non-zeroes.
    """
    zeros = np.count_nonzero(arr == 0)
    non_zeros = np.count_nonzero(arr != 0)
    if non_zeros == 0:
        return 0
    return zeros / non_zeros

# Check function with provided data points
def check_solution():
    test_cases = [
        ([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8], 0.181818),
        ([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8], 0.00),
        ([2, 4, -6, -9, 11, -12, 14, -5, 17], 0.00)
    ]
    
    for arr, expected in test_cases:
        result = zero_count(arr)
        assert np.isclose(result, expected, rel_tol=0.001), f"Failed for {arr}. Expected {expected}, got {result}."
    print("All test cases passed.")

check_solution()
