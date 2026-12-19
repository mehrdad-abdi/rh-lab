def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Args:
    n (int): The position of the octagonal number in the sequence.
    
    Returns:
    int: The nth octagonal number.
    """
    return (3 * n**2 - 2 * n) // 2
