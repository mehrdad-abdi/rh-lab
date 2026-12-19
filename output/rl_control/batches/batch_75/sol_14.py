import math

def perfect_squares(lower, upper):
    """
    Find perfect squares between two given numbers (inclusive).
    
    Args:
    lower (int): The lower bound of the range.
    upper (int): The upper bound of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    squares = []
    start = math.ceil(math.sqrt(lower))
    while start * start <= upper:
        squares.append(start * start)
        start += 1
    return squares

# Check function with provided data points
def check_function():
    assert perfect_squares(1, 30) == [1, 4, 9, 16, 25]
    assert perfect_squares(50, 100) == [64, 81, 100]
    assert perfect_squares(100, 200) == [100, 121, 144, 169, 196]
    print("All tests passed!")

check_function()
