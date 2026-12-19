def is_octagonal(n):
    """
    Calculate the nth octagonal number.

    Args:
    n (int): The position in the sequence of octagonal numbers.

    Returns:
    int: The nth octagonal number.
    """
    # Octagonal number formula: n * (3n - 2)
    return n * (3 * n - 2)
