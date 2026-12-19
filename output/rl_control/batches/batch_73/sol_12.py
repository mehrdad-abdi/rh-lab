def decimal_to_binary(decimal_number):
    """
    Convert a given decimal number to its binary equivalent as a string with no leading zeros.
    
    Args:
    decimal_number (int): The decimal number to convert.
    
    Returns:
    str: The binary equivalent of the decimal number.
    """
    return bin(decimal_number).replace("0b", "")

# Check function with provided data points
def check_solution():
    test_cases = [(8, '1000'), (18, '10010'), (7, '111')]
    for decimal, expected in test_cases:
        result = decimal_to_binary(decimal)
        assert result == expected, f"Expected {expected}, got {result} for input {decimal}"
    print("All test cases passed!")

check_solution()
