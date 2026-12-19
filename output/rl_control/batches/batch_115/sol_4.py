def decimal_to_binary(decimal_number):
    """
    Convert a given decimal number to its binary equivalent as a string.
    
    Parameters:
    decimal_number (int): The decimal number to convert.
    
    Returns:
    str: The binary equivalent of the given decimal number.
    """
    return bin(decimal_number).replace("0b", "")

# Check function to verify the correctness of the solution
def check_solution():
    assert decimal_to_binary(8) == '1000'
    assert decimal_to_binary(18) == '10010'
    assert decimal_to_binary(7) == '111'
    print("All tests passed!")

# Run the check function
check_solution()
