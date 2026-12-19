def odd_Equivalent(binary, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the binary string to the right by one position
        binary = binary[-1] + binary[:-1]
        # Check if the rotated string has an odd number of '1's
        if binary.count('1') % 2 != 0:
            count += 1
    return count
