import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array.

    Args:
    arr (list): The array of integers to analyze.

    Returns:
    float: The ratio of zeroes to non-zeroes.
    """
    non_zero_count = sum(1 for num in arr if num != 0)
    zero_count = len(arr) - non_zero_count
    if zero_count == 0:
        return 0.0  # To avoid division by zero
    return zero_count / non_zero_count
