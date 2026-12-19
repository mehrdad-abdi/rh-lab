def is_octagonal(n):
    """
    Calculate the nth octagonal number.

    Args:
    n (int): The position in the octagonal sequence.

    Returns:
    int: The nth octagonal number.
    """
    return 3 * n * n - 2 * n
