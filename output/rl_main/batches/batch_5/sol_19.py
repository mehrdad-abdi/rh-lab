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
    else:
        catalan = 0
        for i in range(n):
            catalan += catalan_number(i) * catalan_number(n-i-1)
        return catalan
