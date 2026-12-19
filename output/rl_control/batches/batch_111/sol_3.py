def bell_number(n):
    """
    Calculate the nth Bell number.
    
    Args:
    n (int): The order of the Bell number to calculate.
    
    Returns:
    int: The nth Bell number.
    """
    bell_numbers = [0] * (n + 1)
    bell_numbers[0] = 1
    for i in range(1, n + 1):
        bell_numbers[i] = sum(bell_numbers[j] for j in range(i)) * i
    return bell_numbers[n]

# Check function with provided data points
assert bell_number(2) == 2
assert bell_number(10) == 115975
assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
