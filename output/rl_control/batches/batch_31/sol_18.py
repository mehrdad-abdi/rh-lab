def odd_Equivalent(binary_string, rotations):
    count = 0
    length = len(binary_string)
    for _ in range(rotations):
        # Rotate the binary string by one position to the left
        rotated_string = binary_string[1:] + binary_string[0]
        # Check if the rotated string has an odd number of '1's
        if rotated_string.count('1') % 2 != 0:
            count += 1
    return count
