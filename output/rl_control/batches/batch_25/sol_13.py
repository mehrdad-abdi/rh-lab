def is_octagonal(n):
    """
    Calculate the nth octagonal number.

    Parameters:
    n (int): The position in the sequence of octagonal numbers.

    Returns:
    int: The nth octagonal number.
    """
    # Formula to calculate the nth octagonal number
    return n * (3 * n - 2)
