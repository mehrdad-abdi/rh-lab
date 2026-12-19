import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zero elements in an array of integers.
    
    Parameters:
    arr (list): A list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zero elements. Returns 0.0 if all elements are zero.
    """
    if all(x == 0 for x in arr):
        return 0.0
    
    zero_count = arr.count(0)
    non_zero_count = sum(1 for x in arr if x != 0)
    ratio = zero_count / non_zero_count
    return ratio
