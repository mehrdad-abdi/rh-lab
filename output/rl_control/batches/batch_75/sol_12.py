import math

def perfect_squares(start, end):
    """
    Find all perfect squares between two given numbers (inclusive).
    
    Args:
    start (int): The starting number of the range.
    end (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares within the given range.
    """
    squares = []
    for num in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        square = num * num
        if square >= start and square <= end:
            squares.append(square)
    return squares
