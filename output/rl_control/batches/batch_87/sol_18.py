def decimal_to_binary(decimal_number):
    """
    Converts a given decimal number to its binary equivalent as a string.
    
    Args:
    decimal_number (int): The decimal number to convert.
    
    Returns:
    str: The binary equivalent of the decimal number as a string.
    """
    return bin(decimal_number).replace("0b", "")

# Check function to verify the correctness of the solution
def check_function():
    assert decimal_to_binary(8) == '1000', "Test case 1 failed"
    assert decimal_to_binary(18) == '10010', "Test case 2 failed"
    assert decimal_to_binary(7) == '111', "Test case 3 failed"
    assert decimal_to_binary(0) == '0', "Test case 4 failed"
    print("All test cases passed!")

# Run the check function
check_function()
