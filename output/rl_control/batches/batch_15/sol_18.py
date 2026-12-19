def highest_Power_of_2(n):
    """
    Find the highest power of 2 less than or equal to n.

    Args:
    n (int): The number to find the highest power of 2 for.

    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    # Using logarithm base 2 and taking the floor to find the highest power of 2
    return 2 ** (int(n.bit_length() - 1))
