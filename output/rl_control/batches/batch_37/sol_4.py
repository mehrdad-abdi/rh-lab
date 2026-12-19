def is_octagonal(n):
    """
    Calculate the nth octagonal number.

    Args:
    n (int): The position in the sequence of octagonal numbers.

    Returns:
    int: The nth octagonal number.
    """
    if n < 1:
        raise ValueError("n must be a positive integer")
    return 4 * n * (n - 1) + 1
