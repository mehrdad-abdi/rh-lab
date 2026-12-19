import math

def highest_Power_of_2(n):
    """
    Finds the highest power of 2 that is less than or equal to n.
    
    Parameters:
    n (int): The upper limit to find the highest power of 2 for.
    
    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    if n == 0:
        return 0
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function with provided data points
assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32
