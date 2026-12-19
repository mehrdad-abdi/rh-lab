import math

def perfect_squares(lower_bound, upper_bound):
    """
    Find all perfect squares between two given numbers (inclusive).
    
    Parameters:
    lower_bound (int): The lower bound of the range.
    upper_bound (int): The upper bound of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    squares = []
    for num in range(math.ceil(math.sqrt(lower_bound)), math.floor(math.sqrt(upper_bound)) + 1):
        square = num ** 2
        if lower_bound <= square <= upper_bound:
            squares.append(square)
    return squares

# Check function to verify the correctness of the solution
def check_function():
    assert perfect_squares(1, 30) == [1, 4, 9, 16, 25], "Test case 1 failed"
    assert perfect_squares(50, 100) == [64, 81, 100], "Test case 2 failed"
    assert perfect_squares(100, 200) == [100, 121, 144, 169, 196], "Test case 3 failed"
    assert perfect_squares(25, 36) == [25], "Test case 4 failed"
    print("All test cases passed!")

check_function()
