def catalan_number(n):
    """
    Calculate the nth Catalan number using a recursive approach.
    """
    if n <= 1:
        return 1
    else:
        return (2 * (2 * n - 1)) * catalan_number(n - 1) // (n + 1)
