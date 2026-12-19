def differ_At_One_Bit_Pos(x, y):
    """
    Checks if two numbers differ at exactly one bit position.
    
    Args:
    x (int): The first number.
    y (int): The second number.
    
    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    return bin(x ^ y).count('1') == 1

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        (13, 9, True),
        (15, 8, False),
        (2, 4, False),
        (2, 3, True),
        (5, 1, True),
        (1, 5, True)
    ]
    
    for x, y, expected in test_cases:
        assert differ_At_One_Bit_Pos(x, y) == expected, f"Failed for {x} and {y}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
