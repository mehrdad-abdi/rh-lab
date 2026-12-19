def decimal_to_binary(decimal):
    """
    Convert a decimal number to its binary equivalent as a string without leading zeros.
    
    Args:
    decimal (int): The decimal number to convert.
    
    Returns:
    str: The binary representation of the decimal number as a string.
    """
    return bin(decimal).replace("0b", "")

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(8, '1000'), (18, '10010'), (7, '111')]
    all_passed = True
    for decimal, expected in test_cases:
        result = decimal_to_binary(decimal)
        if result != expected:
            print(f"Test failed for decimal {decimal}. Expected {expected}, got {result}")
            all_passed = False
    if all_passed:
        print("All test cases passed!")

# Run the check function
check_solution()
