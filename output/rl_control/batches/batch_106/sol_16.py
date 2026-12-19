def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.
    
    :param num1: First integer.
    :param num2: Second integer.
    :return: True if the numbers differ at exactly one bit, False otherwise.
    """
    xor_result = num1 ^ num2
    return xor_result.bit_count() == 1

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        (13, 9, True),
        (15, 8, False),
        (2, 4, False),
        (2, 3, True),
        (5, 1, True),
        (1, 5, True),
    ]
    
    for num1, num2, expected in test_cases:
        assert differ_At_One_Bit_Pos(num1, num2) == expected, f"Failed for {num1} and {num2}"
    print("All test cases passed!")

# Run the check function
check_solution()
