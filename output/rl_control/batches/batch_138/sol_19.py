def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the binary string to the left by one position
        binary_string = binary_string[1:] + binary_string[0]
        # Check if the rotated string has an odd count of ones
        if binary_string.count('1') % 2 == 1:
            count += 1
    return count
