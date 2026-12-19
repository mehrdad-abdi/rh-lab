import math

def perfect_squares(start, end):
    """
    Find all perfect squares between two given numbers (inclusive).
    
    Parameters:
    start (int): The starting number.
    end (int): The ending number.
    
    Returns:
    list: A list of perfect squares between start and end (inclusive).
    """
    squares = []
    for num in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        square = num ** 2
        if start <= square <= end:
            squares.append(square)
    return squares

# Check function to verify the correctness of the solution
def check():
    assert perfect_squares(1, 30) == [1, 4, 9, 16, 25], "Test case 1 failed"
    assert perfect_squares(50, 100) == [64, 81, 100], "Test case 2 failed"
    assert perfect_squares(100, 200) == [100, 121, 144, 169, 196], "Test case 3 failed"
    print("All test cases passed!")

check()
