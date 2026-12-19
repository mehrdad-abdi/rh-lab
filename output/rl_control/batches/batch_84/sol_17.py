import numpy as np

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zero elements in an array.

    Parameters:
    arr (list): The input list of integers.

    Returns:
    float: The ratio of zeroes to non-zero elements.
    """
    non_zero_count = np.count_nonzero(arr)
    zero_count = len(arr) - non_zero_count
    if zero_count == 0:
        return 0
    return zero_count / non_zero_count

# Check function with provided data points
def check_function():
    assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
    assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
    assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
    print("All tests passed!")

check_function()
