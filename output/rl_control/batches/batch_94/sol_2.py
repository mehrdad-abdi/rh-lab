def odd_Equivalent(binary_string, rotations):
    """
    Find the number of numbers with an odd value when rotating a binary string the given number of times.

    :param binary_string: The binary string to rotate.
    :param rotations: The number of rotations to perform.
    :return: The count of numbers with an odd value after the rotations.
    """
    count_odd = 0
    for _ in range(rotations):
        # Perform the rotation by shifting the string left by one position
        binary_string = binary_string[1:] + binary_string[0]
        # Check if the last digit of the binary string is 1 (odd)
        if int(binary_string[-1]) == 1:
            count_odd += 1
    return count_odd

# Check function with provided data points
assert odd_Equivalent("011001", 6) == 3
assert odd_Equivalent("11011", 5) == 4
assert odd_Equivalent("1010", 4) == 2
