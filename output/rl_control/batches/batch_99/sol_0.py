def perfect_squares(start, end):
    """
    Finds all perfect squares between two given numbers (inclusive).
    
    Parameters:
    start (int): The starting number of the range.
    end (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    squares = []
    for num in range(int(start**0.5) + 1, int(end**0.5) + 1):
        square = num ** 2
        if start <= square <= end:
            squares.append(square)
    return squares

# Check function to verify the correctness of the solution
def check_solution():
    assert perfect_squares(1, 30) == [1, 4, 9, 16, 25], "Test case 1 failed"
    assert perfect_squares(50, 100) == [64, 81, 100], "Test case 2 failed"
    assert perfect_squares(100, 200) == [100, 121, 144, 169, 196], "Test case 3 failed"
    print("All test cases passed!")

# Run the check function
check_solution()
