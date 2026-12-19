def odd_Equivalent(binary_string, rotations):
    """
    Given a binary string and the number of rotations, return the number of numbers
    with an odd value after each rotation.
    
    :param binary_string: A string representing the binary number.
    :param rotations: An integer representing the number of rotations.
    :return: An integer representing the count of numbers with an odd value.
    """
    odd_count = 0
    for _ in range(rotations):
        # Rotate the string by one character to the left
        binary_string = binary_string[1:] + binary_string[0]
        # Count the number of '1's in the rotated string
        odd_count += binary_string.count('1')
    return odd_count
