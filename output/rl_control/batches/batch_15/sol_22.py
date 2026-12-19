def highest_Power_of_2(n):
    """
    Find the highest power of 2 less than or equal to n.

    Parameters:
    n (int): The number to find the highest power of 2 for.

    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    # If n is less than 2, return 0
    if n < 2:
        return 0
    
    # Initialize the power of 2
    power = 1
    
    # Increment the power until it exceeds n
    while power < n:
        power <<= 1
    
    # Return the power of 2 that is less than or equal to n
    return power >> 1
