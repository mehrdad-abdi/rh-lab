def decimal_to_binary(decimal_number):
    """
    Convert a given decimal number to its binary equivalent as a string with no leading zeros.

    Args:
    decimal_number (int): The decimal number to convert.

    Returns:
    str: The binary representation of the decimal number as a string.
    """
    return bin(decimal_number).replace("0b", "")

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(8, '1000'), (18, '10010'), (7, '111')]
    for decimal, expected in test_cases:
        assert decimal_to_binary(decimal) == expected, f"Failed for {decimal}"
    print("All test cases passed!")

# Run the check function
check_solution()
