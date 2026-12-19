def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the binary string to the left by one position
        rotated_str = binary_str[1:] + binary_str[0]
        # Check if the rotated string has an odd number of 1s
        if rotated_str.count('1') % 2 != 0:
            count += 1
    return count
