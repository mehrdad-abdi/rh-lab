def count_divisors(n):
    """
    Returns True if the number of divisors of n is even, False otherwise.
    
    Args:
    n (int): The number to check.
    
    Returns:
    bool: True if the count of divisors is even, False otherwise.
    """
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            count += 1
            if i != n // i:
                count += 1
    return count % 2 == 0

# Check function with provided data points
assert count_divisors(10) == True
assert count_divisors(100) == False
assert count_divisors(125) == True
