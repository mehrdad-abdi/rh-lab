import math

def bell_number(n):
    """
    Calculate the number of ways to partition a set of Bell numbers.
    
    Args:
    n (int): The order of the Bell number to calculate.
    
    Returns:
    int: The number of ways to partition a set of Bell numbers up to n.
    """
    # Initialize the first few Bell numbers
    bell_numbers = [0] * (n + 1)
    bell_numbers[0] = 1
    
    for i in range(1, n + 1):
        bell_numbers[i] = 0
        for j in range(i):
            bell_numbers[i] += bell_numbers[j] * math.comb(i - 1, j)
    
    return bell_numbers[n]
