def odd_Equivalent(binary_string, rotations):
    """
    This function takes a binary string and the number of rotations as input.
    It returns the count of numbers that have an odd value after performing the given number of rotations.
    
    :param binary_string: The input binary string.
    :param rotations: The number of rotations to perform.
    :return: The count of numbers with an odd value after rotations.
    """
    count = 0
    for _ in range(rotations):
        # Rotate the binary string
        binary_string = binary_string[-1] + binary_string[:-1]
        # Check if the last digit is odd
        if binary_string[-1] == '1':
            count += 1
    return count

# Test cases
assert odd_Equivalent("011001", 6) == 3
assert odd_Equivalent("11011", 5) == 4
assert odd_Equivalent("1010", 4) == 2
