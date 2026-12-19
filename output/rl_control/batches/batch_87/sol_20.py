def decimal_to_binary(decimal_number):
    """
    Convert a given decimal number to its binary equivalent as a string.
    
    :param decimal_number: An integer representing the decimal number to be converted.
    :return: A string representing the binary equivalent of the input decimal number.
    """
    return bin(decimal_number).replace("0b", "")

# Check function to verify the correctness of the solution
def check_solution():
    assert decimal_to_binary(8) == '1000', "Test case 1 failed"
    assert decimal_to_binary(18) == '10010', "Test case 2 failed"
    assert decimal_to_binary(7) == '111', "Test case 3 failed"
    print("All test cases passed!")

# Running the check function
check_solution()
