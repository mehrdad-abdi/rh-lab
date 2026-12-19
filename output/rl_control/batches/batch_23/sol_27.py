def highest_Power_of_2(n):
    """
    Finds the highest power of 2 less than or equal to n.

    Args:
    n (int): The upper limit.

    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power
