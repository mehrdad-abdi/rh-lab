def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the binary string by one position to the left
        binary_string = binary_string[1:] + binary_string[0]
        # Check if the last character of the rotated string is odd
        if binary_string[-1] == '1':
            count += 1
    return count
