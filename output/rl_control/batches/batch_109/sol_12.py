import math

def perfect_squares(a, b):
    """
    Generate a list of perfect squares within the range [a, b].
    
    Parameters:
    a (int): The lower bound of the range.
    b (int): The upper bound of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    squares = []
    start = math.ceil(math.sqrt(a))
    end = math.floor(math.sqrt(b))
    for num in range(start, end + 1):
        square = num * num
        if a <= square <= b:
            squares.append(square)
    return squares

# Check function with provided data points
assert perfect_squares(1, 30) == [1, 4, 9, 16, 25]
assert perfect_squares(50, 100) == [64, 81, 100]
assert perfect_squares(100, 200) == [100, 121, 144, 169, 196]
