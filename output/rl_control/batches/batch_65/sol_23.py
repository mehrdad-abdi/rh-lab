def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    An octagonal number is a figurate number that represents an octagon.
    The nth octagonal number is given by the formula: 3n^2 - 2n.
    
    Parameters:
    n (int): The position in the sequence of octagonal numbers.
    
    Returns:
    int: The nth octagonal number.
    """
    return 3 * n ** 2 - 2 * n
