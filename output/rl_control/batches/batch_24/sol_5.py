import math

def zero_count(numbers):
    """
    Calculate the ratio of zeroes to non-zeroes in the given array of integers.
    
    Parameters:
    numbers (list): A list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zeroes, rounded to 5 decimal places.
    """
    total_zeros = numbers.count(0)
    total_non_zeros = sum(1 for num in numbers if num != 0)
    if total_non_zeros == 0:
        return 0
    ratio = total_zeros / total_non_zeros
    return round(ratio, 5)
