def catalan_number(n):
    """
    Calculate the nth Catalan number.

    Args:
    n (int): The position in the Catalan sequence.

    Returns:
    int: The nth Catalan number.
    """
    if n <= 1:
        return 1
    catalan = 0
    for i in range(n):
        catalan += catalan_number(i) * catalan_number(n - i - 1)
    return catalan

# Test cases
assert catalan_number(10) == 16796
assert catalan_number(9) == 4862
assert catalan_number(7) == 429
