def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the binary string to the right by one position
        binary_string = binary_string[-1] + binary_string[:-1]
        # Check if the rotated string has an odd number of 1s
        if binary_string.count('1') % 2 != 0:
            count += 1
    return count
