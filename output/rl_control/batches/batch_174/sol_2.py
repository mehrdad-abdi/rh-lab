def highest_Power_of_2(n):
    """
    Finds the highest power of 2 that is less than or equal to n.

    Args:
    n (int): The upper limit to find the highest power of 2.

    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    power = 1
    while power <= n:
        power *= 2
    return power // 2

# Test cases
assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32
