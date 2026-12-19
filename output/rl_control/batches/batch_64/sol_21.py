from math import comb

def bell_number(n):
    """
    Calculate the nth Bell number.
    
    Parameters:
    n (int): The order of the Bell number to calculate.
    
    Returns:
    int: The nth Bell number.
    """
    if n == 0:
        return 1
    b = 0
    for k in range(n + 1):
        b += comb(n, k) * bell_number(k - 1)
    return b
