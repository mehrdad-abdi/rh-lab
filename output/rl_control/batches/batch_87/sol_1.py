import math

def perfect_squares(start, end):
    """
    Returns a list of perfect squares between start and end (inclusive).
    
    Parameters:
    start (int): The starting number of the range.
    end (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares within the given range.
    """
    squares = []
    lower_bound = math.ceil(math.sqrt(start))
    upper_bound = math.floor(math.sqrt(end))
    
    for num in range(lower_bound, upper_bound + 1):
        square = num ** 2
        if square >= start and square <= end:
            squares.append(square)
    
    return squares

# Check function with provided data points
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
