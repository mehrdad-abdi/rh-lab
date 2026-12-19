def catalan_number(n):
    """
    Calculate the nth Catalan number.
    
    Args:
    n (int): The position in the Catalan number sequence.
    
    Returns:
    int: The nth Catalan number.
    """
    # Base cases
    if n == 0 or n == 1:
        return 1
    
    # Recursive calculation
    res = 0
    for i in range(n):
        res += catalan_number(i) * catalan_number(n-i-1)
    
    return res
