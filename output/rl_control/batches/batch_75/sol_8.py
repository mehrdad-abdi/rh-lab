import math

def perfect_squares(start, end):
    """
    This function returns a list of perfect squares between two given numbers.
    
    Parameters:
    start (int): The starting number of the range.
    end (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    squares = []
    for num in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        square = num ** 2
        if start <= square <= end:
            squares.append(square)
    return squares
