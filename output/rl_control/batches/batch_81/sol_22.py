def odd_Equivalent(binary_str, rotations):
    """
    Calculate the number of binary strings of length `rotations`
    that have an odd number of '1's when rotated.
    
    :param binary_str: A string representing a binary number.
    :param rotations: An integer representing the number of rotations to perform.
    :return: An integer representing the count of binary strings with an odd count of '1's.
    """
    count = 0
    for _ in range(rotations):
        # Perform a rotation of the binary string
        binary_str = binary_str[1:] + binary_str[0]
        # Check if the count of '1's in the rotated string is odd
        if binary_str.count('1') % 2 != 0:
            count += 1
    return count

# Check function to verify the correctness of the solution
def check_solution():
    assert odd_Equivalent("011001",6) == 3
    assert odd_Equivalent("11011",5) == 4
    assert odd_Equivalent("1010",4) == 2
    print("All tests passed!")

# Run the check function
check_solution()
