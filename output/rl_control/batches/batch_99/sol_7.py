import math

def perfect_squares(start, end):
    """
    Find all perfect squares between two given numbers (inclusive).
    
    :param start: The starting number.
    :param end: The ending number.
    :return: A list of perfect squares within the given range.
    """
    squares = []
    for num in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        square = num * num
        if start <= square <= end:
            squares.append(square)
    return squares

# Test cases to verify the correctness of the function
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
