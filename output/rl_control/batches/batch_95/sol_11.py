def decimal_to_binary(number):
    """
    Convert a given decimal number to its binary equivalent as a string without leading zeros.
    
    :param number: The decimal number to convert.
    :return: The binary equivalent as a string.
    """
    return bin(number).replace("0b", "")

# Check function to verify the correctness of the solution
def check_solution():
    assert decimal_to_binary(8) == '1000', "Test case 1 failed"
    assert decimal_to_binary(18) == '10010', "Test case 2 failed"
    assert decimal_to_binary(7) == '111', "Test case 3 failed"
    print("All test cases passed!")

check_solution()
