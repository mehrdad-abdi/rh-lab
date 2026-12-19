import math

def perfect_squares(start, end):
    """
    Find all perfect squares between two given numbers (inclusive).
    
    Args:
    start (int): The starting number.
    end (int): The ending number.
    
    Returns:
    list: A list of all perfect squares between the two numbers, inclusive.
    """
    squares = []
    for num in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        if start <= num * num <= end:
            squares.append(num * num)
    return squares

# Check function with provided data points
assert perfect_squares(1,30) == [1, 4, 9, 16, 25]
assert perfect_squares(50,100) == [64, 81, 100]
assert perfect_squares(100,200) == [100, 121, 144, 169, 196]
