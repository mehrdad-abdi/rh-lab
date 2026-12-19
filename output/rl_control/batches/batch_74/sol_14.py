import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.
    
    Parameters:
    arr (list of int): The array of integers to process.
    
    Returns:
    float: The ratio of zeroes to non-zeroes. If there are no non-zero elements, returns 0.0.
    """
    zero_count = sum(1 for num in arr if num == 0)
    non_zero_count = sum(1 for num in arr if num != 0)
    if non_zero_count == 0:
        return 0.0
    return zero_count / non_zero_count
