import numpy as np
from scipy import stats

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in the given array.

    Parameters:
    arr (np.array): The input array of integers.

    Returns:
    float: The ratio of zeroes to non-zeroes.
    """
    non_zero_count = np.sum(arr != 0)
    zero_count = len(arr) - non_zero_count
    if zero_count == 0:
        return 0
    return zero_count / non_zero_count

# Check function with provided data points
def check_solution():
    test_cases = [
        ([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8], 0.181818),
        ([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8], 0.00),
        ([2, 4, -6, -9, 11, -12, 14, -5, 17], 0.00),
    ]
    
    for arr, expected in test_cases:
        result = zero_count(arr)
        assert math.isclose(result, expected, rel_tol=0.001), f"Failed for {arr}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

check_solution()
