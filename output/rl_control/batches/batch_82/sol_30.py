def bell_number(n):
    """
    Calculate the number of ways to partition a set of Bell numbers.
    
    Args:
    n (int): The input integer to calculate the Bell number for.
    
    Returns:
    int: The Bell number for the given input.
    """
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * bell[i - j - 1]
    return bell[n]
