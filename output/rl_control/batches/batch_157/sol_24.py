def perfect_squares(start, end):
    """
    Find all perfect squares between two given numbers.
    
    Args:
    start (int): The starting number of the range.
    end (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares within the given range.
    """
    perfect_squares_list = []
    for num in range(start, end + 1):
        root = int(num ** 0.5)
        if root * root == num:
            perfect_squares_list.append(num)
    return perfect_squares_list

# Check function with provided data points
assert perfect_squares(1, 30) == [1, 4, 9, 16, 25]
assert perfect_squares(50, 100) == [64, 81, 100]
assert perfect_squares(100, 200) == [100, 121, 144, 169, 196]
