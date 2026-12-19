def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.
    
    Parameters:
    - n: An integer.
    
    Returns:
    - The highest power of 2 less than or equal to n.
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power
