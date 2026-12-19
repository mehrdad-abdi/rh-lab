import math

def perfect_squares(low, high):
    """
    Generate a list of perfect squares between two given numbers (inclusive).
    
    Parameters:
    low (int): The starting number of the range.
    high (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    start_square = math.ceil(math.sqrt(low))
    end_square = math.floor(math.sqrt(high))
    perfect_squares_list = []
    for num in range(start_square, end_square + 1):
        perfect_squares_list.append(num ** 2)
    return perfect_squares_list

# Check function to verify the correctness of the solution
def check_solution():
    assert perfect_squares(1,30)==[1, 4, 9, 16, 25], "Test case 1 failed"
    assert perfect_squares(50,100)==[64, 81, 100], "Test case 2 failed"
    assert perfect_squares(100,200)==[100, 121, 144, 169, 196], "Test case 3 failed"
    print("All test cases passed!")

check_solution()
