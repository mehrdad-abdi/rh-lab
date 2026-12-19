def decimal_to_binary(decimal):
    """
    Convert a given decimal number to its binary equivalent as a string.
    
    Args:
    decimal (int): The decimal number to convert.
    
    Returns:
    str: The binary equivalent of the decimal number as a string without leading zeros.
    """
    return bin(decimal).replace("0b", "")

# Check function to verify the correctness of the solution
def check_solution():
    assert decimal_to_binary(8) == '1000'
    assert decimal_to_binary(18) == '10010'
    assert decimal_to_binary(7) == '111'
    assert decimal_to_binary(0) == '0'
    assert decimal_to_binary(1) == '1'
    print("All test cases passed!")

check_solution()
