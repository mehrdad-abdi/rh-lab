def odd_Equivalent(binary_str, rotations):
    n = len(binary_str)
    count = 0
    for i in range(rotations):
        # Rotate the binary string to the left by one position
        binary_str = binary_str[1:] + binary_str[0]
        # Check if the rotated string has an odd count of ones
        count += binary_str.count('1') % 2 == 1
    return count
