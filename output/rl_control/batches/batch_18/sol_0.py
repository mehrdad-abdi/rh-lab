def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.

    Args:
    num1 (int): The first number.
    num2 (int): The second number.

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to get the bits that differ
    xor_result = num1 ^ num2
    # Count the number of set bits in the XOR result
    count = bin(xor_result).count('1')
    # Return True if there's exactly one bit difference, False otherwise
    return count == 1
