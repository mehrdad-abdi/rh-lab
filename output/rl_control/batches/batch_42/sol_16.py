def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if the two numbers differ at exactly one bit position.

    Args:
    num1 (int): First integer.
    num2 (int): Second integer.

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    count = 0
    while num1 > 0 and num2 > 0:
        if num1 % 2 != num2 % 2:
            count += 1
        num1 //= 2
        num2 //= 2
    if num1 > 0:
        count += num1.bit_length()
    elif num2 > 0:
        count += num2.bit_length()
    return count == 1
