def perfect_squares(start, end):
    """
    Returns a list of perfect squares between start and end (inclusive).
    
    Parameters:
    start (int): The starting integer.
    end (int): The ending integer.
    
    Returns:
    list: A list of perfect squares within the given range.
    """
    squares = []
    for num in range(int(start**0.5) + 1, int(end**0.5) + 1):
        square = num ** 2
        if start <= square <= end:
            squares.append(square)
    return squares

# Check function with provided data points
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
