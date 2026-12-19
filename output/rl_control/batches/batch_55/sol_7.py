def differ_At_One_Bit_Pos(n1, n2):
    """
    Check if two numbers differ at exactly one bit position.

    Parameters:
    - n1: First number
    - n2: Second number

    Returns:
    - True if the numbers differ at exactly one bit position, False otherwise.
    """
    return bin(n1 ^ n2).count('1') == 1
