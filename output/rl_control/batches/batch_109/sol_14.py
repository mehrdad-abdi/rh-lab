import math

def perfect_squares(start, end):
    """
    Find all perfect squares between two given numbers (inclusive).

    Parameters:
    start (int): The starting number of the range.
    end (int): The ending number of the range.

    Returns:
    list: A list of perfect squares within the given range.
    """
    squares = []
    for num in range(start, end + 1):
        root = int(math.sqrt(num))
        if root * root == num:
            squares.append(num)
    return squares

# Check function to verify the correctness of the solution
def check():
    assert perfect_squares(1, 30) == [1, 4, 9, 16, 25]
    assert perfect_squares(50, 100) == [64, 81, 100]
    assert perfect_squares(100, 200) == [100, 121, 144, 169, 196]
    print("All tests passed!")

check()
