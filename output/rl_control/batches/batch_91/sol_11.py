def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.
    
    :param num1: First number to compare.
    :param num2: Second number to compare.
    :return: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to find the positions of differing bits
    xor_result = num1 ^ num2
    
    # Count the number of differing bits
    count = bin(xor_result).count('1')
    
    # Return True if there's exactly one differing bit, False otherwise
    return count == 1

# Test cases to verify the correctness of the function
def check_solution():
    test_cases = [
        (13, 9, True),
        (15, 8, False),
        (2, 4, False),
        (2, 3, True),
        (5, 1, True),
        (1, 5, True)
    ]
    
    for num1, num2, expected in test_cases:
        result = differ_At_One_Bit_Pos(num1, num2)
        assert result == expected, f"Failed for {num1} and {num2}: expected {expected}, got {result}"
    
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
