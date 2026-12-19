def odd_Equivalent(binary_string, rotations):
    """
    Rotate a binary string 'binary_string' the given number of times and count how many of these rotations result in an odd number of 1s.
    
    :param binary_string: The binary string to rotate.
    :param rotations: The number of times to rotate the string.
    :return: The count of rotations that result in an odd number of 1s.
    """
    count = 0
    for _ in range(rotations):
        count += binary_string.count('1')
        binary_string = binary_string[1:] + binary_string[0]
    return count % 2 != 0

# Check function to verify the correctness of the solution
def check_function():
    assert odd_Equivalent("011001", 6) == 3, "Test case 1 failed"
    assert odd_Equivalent("11011", 5) == 4, "Test case 2 failed"
    assert odd_Equivalent("1010", 4) == 2, "Test case 3 failed"
    print("All test cases passed!")

# Running the check function
check_function()
