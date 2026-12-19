import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.
    
    Args:
    arr (list): The input list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zeroes in the array. If all elements are zeroes,
           the ratio is considered as 0.
    """
    total_elements = len(arr)
    zeroes_count = arr.count(0)
    non_zero_count = total_elements - zeroes_count
    
    if non_zero_count == 0:
        return 0.0
    
    ratio = zeroes_count / non_zero_count
    return ratio
