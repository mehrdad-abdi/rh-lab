def differ_At_One_Bit_Pos(x, y):
    """
    Check if two numbers differ at exactly one bit position.

    Args:
    x (int): The first number.
    y (int): The second number.

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to get a number with bits set at positions where they differ
    diff = x ^ y

    # Check if the result has only one bit set
    return bin(diff).count('1') == 1
