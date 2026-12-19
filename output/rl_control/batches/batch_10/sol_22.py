def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Parameters:
    n (int): The position of the octagonal number to calculate.
    
    Returns:
    int: The nth octagonal number.
    """
    return n * (3 * n - 2)
