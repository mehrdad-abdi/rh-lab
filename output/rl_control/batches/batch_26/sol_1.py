def decimal_to_binary(decimal):
    """
    Convert a given decimal number to its binary equivalent as a string without leading zeros.
    
    :param decimal: int - The decimal number to convert.
    :return: str - The binary representation of the decimal number.
    """
    return bin(decimal).replace("0b", "")

# Check function to verify the correctness of the solution
def check_conversion():
    test_cases = [(8, '1000'), (18, '10010'), (7, '111')]
    for decimal, expected in test_cases:
        result = decimal_to_binary(decimal)
        assert result == expected, f"Expected {expected}, got {result} for input {decimal}"
    print("All test cases passed!")

# Running the check function
check_conversion()
