def catalan_number(n):
    """
    Calculate the nth Catalan number.

    Args:
    n (int): The position of the Catalan number to calculate.

    Returns:
    int: The nth Catalan number.
    """
    # Base case: The 0th Catalan number is 1
    if n == 0:
        return 1
    # Initialize the result to 1
    result = 1
    # Calculate the nth Catalan number using a loop
    for i in range(1, n + 1):
        result *= (2 * (2 * i - 1) / i)
        result //= i
    return int(result)
