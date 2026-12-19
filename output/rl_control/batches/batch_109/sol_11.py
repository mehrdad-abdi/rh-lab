def perfect_squares(start, end):
    """
    Finds all perfect squares between two given numbers (inclusive).
    
    Args:
    start (int): The starting number of the range.
    end (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    perfect_squares_list = []
    for num in range(int(start**0.5) + 1, int(end**0.5) + 1):
        perfect_square = num * num
        if start <= perfect_square <= end:
            perfect_squares_list.append(perfect_square)
    return perfect_squares_list

# Check function to verify the correctness of the solution
def check_solution():
    assert perfect_squares(1, 30) == [1, 4, 9, 16, 25]
    assert perfect_squares(50, 100) == [64, 81, 100]
    assert perfect_squares(100, 200) == [100, 121, 144, 169, 196]
    print("All test cases passed!")

check_solution()
