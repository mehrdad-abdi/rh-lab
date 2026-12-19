def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.
    
    Parameters:
    num1 (int): The first number.
    num2 (int): The second number.
    
    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    xor_result = num1 ^ num2
    # Count the number of set bits in the result
    count = bin(xor_result).count('1')
    return count == 1

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [
        (13, 9, True),
        (15, 8, False),
        (2, 4, False),
        (2, 3, True),
        (5, 1, True),
        (1, 5, True)
    ]
    
    for num1, num2, expected in test_cases:
        assert differ_At_One_Bit_Pos(num1, num2) == expected, f"Failed for {num1} and {num2}"
    print("All test cases passed successfully.")

# Run the check function
check_function()
