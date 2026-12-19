def decimal_to_binary(decimal):
    """
    Convert a given decimal number to its binary equivalent as a string without leading zeros.
    
    Args:
    decimal (int): The decimal number to be converted.
    
    Returns:
    str: The binary equivalent of the given decimal number as a string.
    """
    return bin(decimal).replace("0b", "")

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(8, '1000'), (18, '10010'), (7, '111')]
    for decimal, expected in test_cases:
        result = decimal_to_binary(decimal)
        assert result == expected, f"Failed for {decimal}: expected {expected}, got {result}"
    print("All test cases passed!")

check_solution()
