def catalan_number(n):
    """
    Calculate the nth Catalan number.

    Args:
    n (int): The position in the Catalan sequence.

    Returns:
    int: The nth Catalan number.
    """
    if n == 0:
        return 1
    catalan_values = [0] * (n + 1)
    catalan_values[0] = 1
    catalan_values[1] = 1

    for i in range(2, n + 1):
        catalan_values[i] = 0
        for j in range(i):
            catalan_values[i] += catalan_values[j] * catalan_values[i - j - 1]

    return catalan_values[n]
