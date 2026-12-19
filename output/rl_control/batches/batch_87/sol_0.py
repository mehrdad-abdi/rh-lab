def perfect_squares(start, end):
    """
    Find all perfect squares between start and end (inclusive).
    
    Args:
    start (int): The start of the range.
    end (int): The end of the range.
    
    Returns:
    list: A list of perfect squares between start and end.
    """
    squares = []
    for num in range(int(start**0.5) + 1, int(end**0.5) + 1):
        square = num ** 2
        if start <= square <= end:
            squares.append(square)
    return squares

# Check function to verify the correctness of the solution
def check_solution():
    assert perfect_squares(1,30) == [1, 4, 9, 16, 25], "Test case 1 failed"
    assert perfect_squares(50,100) == [64, 81, 100], "Test case 2 failed"
    assert perfect_squares(100,200) == [100, 121, 144, 169, 196], "Test case 3 failed"
    print("All test cases passed!")

check_solution()
