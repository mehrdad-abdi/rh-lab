def odd_Equivalent(binary_string, rotations):
    """
    Function to find the number of numbers with an odd value when rotating a binary string the given number of times.
    
    :param binary_string: A string representing the binary number.
    :param rotations: An integer representing the number of rotations.
    :return: An integer representing the count of numbers with an odd value after rotations.
    """
    def rotate_string(s):
        # Rotate the string by one character to the left
        return s[1:] + s[0]

    count = 0
    for _ in range(rotations):
        binary_string = rotate_string(binary_string)
        if int(binary_string, 2) % 2 != 0:
            count += 1
    return count
