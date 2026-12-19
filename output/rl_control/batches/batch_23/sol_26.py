def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.

    Args:
    n (int): The integer to find the highest power of 2 for.

    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    if n == 0:
        return 0
    power = 1
    while power * 2 <= n:
        power *= 2
    return power
