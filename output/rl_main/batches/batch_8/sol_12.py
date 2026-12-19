def odd_Equivalent(s, k):
    """
    Find the number of numbers with an odd value when rotating a binary string the given number of times.
    
    Args:
    s (str): The binary string to rotate.
    k (int): The number of rotations to perform.
    
    Returns:
    int: The number of numbers with an odd value after the rotations.
    """
    # Count the number of '1's in the original string
    ones_count = s.count('1')
    
    # Calculate the number of odd values after k rotations
    odd_values = ones_count * (2 ** (k - ones_count)) + (2 ** ones_count) - ones_count
    
    return odd_values
