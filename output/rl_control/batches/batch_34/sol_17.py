def perfect_squares(start, end):
    """
    Returns a list of perfect squares between the given start and end numbers.
    
    Args:
    start (int): The starting number of the range.
    end (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    return [i**2 for i in range(int(start**0.5) + 1, int(end**0.5) + 1)]

# Test cases
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
