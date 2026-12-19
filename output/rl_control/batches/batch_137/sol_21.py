def decimal_to_binary(decimal):
    """
    Convert a given decimal number to its binary equivalent as a string.
    
    :param decimal: The decimal number to convert.
    :return: The binary equivalent as a string.
    """
    return bin(decimal).replace("0b", "")

# Check function to verify the correctness of the solution
def check_function():
    assert decimal_to_binary(8) == '1000'
    assert decimal_to_binary(18) == '10010'
    assert decimal_to_binary(7) == '111'
    print("All test cases passed!")

check_function()
