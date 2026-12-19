import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zero elements in the given array.

    Parameters:
    arr (list): The input list of integers.

    Returns:
    float: The ratio of zeroes to non-zero elements.
    """
    total_zeros = arr.count(0)
    total_non_zeroes = sum(1 for num in arr if num != 0)
    return total_zeros / total_non_zeroes if total_non_zeroes != 0 else 0

# Check function with provided data points
def check_solution():
    assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
    assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
    assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
    print("All checks passed.")

check_solution()
