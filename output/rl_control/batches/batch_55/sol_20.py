def highest_Power_of_2(n):
    """
    Finds the highest power of 2 that is less than or equal to n.

    Args:
    n (int): The upper limit number.

    Returns:
    int: The highest power of 2.
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Test cases to verify the correctness of the function
assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32
