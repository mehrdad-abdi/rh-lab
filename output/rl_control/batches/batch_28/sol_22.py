def differ_At_One_Bit_Pos(x, y):
    """
    Check if two numbers differ at exactly one bit position.
    
    Args:
    x (int): First number
    y (int): Second number
    
    Returns:
    bool: True if the numbers differ at one bit position, False otherwise.
    """
    # XOR the two numbers to find the differing bits
    diff = x ^ y
    # Check if there is exactly one bit set in the difference
    return (diff & (diff - 1)) == 0
