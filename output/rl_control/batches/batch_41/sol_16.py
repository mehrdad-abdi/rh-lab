def highest_Power_of_2(n):
    """
    Finds the highest power of 2 that is less than or equal to n.

    Args:
    n (int): The number to find the highest power of 2 for.

    Returns:
    int: The highest power of 2 that is less than or equal to n.
    """
    if n <= 1:
        return n
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Test cases to verify the solution
assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32
