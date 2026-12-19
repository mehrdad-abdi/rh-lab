def differ_At_One_Bit_Pos(x, y):
    """
    Check if two numbers differ at exactly one bit position.
    
    Args:
    x (int): First integer.
    y (int): Second integer.
    
    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    xor_result = x ^ y
    count = 0
    while xor_result:
        count += xor_result & 1
        xor_result >>= 1
    return count == 1

# Check function with provided data points
def check_function():
    test_cases = [
        (13, 9, True),
        (15, 8, False),
        (2, 4, False),
        (2, 3, True),
        (5, 1, True),
        (1, 5, True)
    ]
    
    for x, y, expected in test_cases:
        result = differ_At_One_Bit_Pos(x, y)
        assert result == expected, f"Failed for {x} and {y}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

check_function()
