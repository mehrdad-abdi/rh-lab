def differ_At_One_Bit_Pos(x, y):
    """
    Check if two numbers differ at exactly one bit position.

    Args:
    x (int): First integer.
    y (int): Second integer.

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to get a number that has bits set where x and y differ
    xor_result = x ^ y
    # Count the number of set bits in the result
    count = bin(xor_result).count('1')
    return count == 1

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
