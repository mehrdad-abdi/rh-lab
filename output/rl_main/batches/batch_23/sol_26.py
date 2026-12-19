import math

def highest_Power_of_2(n):
    """
    Finds the highest power of 2 less than or equal to n.

    Parameters:
    n (int): The number to find the highest power of 2 for.

    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    if n == 0:
        return 0
    power = 1
    while power < n:
        power *= 2
    return power // 2
