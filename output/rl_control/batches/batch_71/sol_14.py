from math import comb

def bell_number(n):
    """
    Calculate the number of ways to partition a set of Bell numbers.
    
    Args:
    n (int): The order of the Bell number to calculate.
    
    Returns:
    int: The Bell number for the given order.
    """
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    
    for k in range(1, n + 1):
        bell[k] = 0
        for j in range(k):
            bell[k] += comb(k, j) * bell[j]
    
    return bell[n]
