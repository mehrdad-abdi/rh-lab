def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the string by moving the first character to the end
        binary_string = binary_string[1:] + binary_string[0]
        # Check if the binary string represents an odd number
        if int(binary_string, 2) % 2 != 0:
            count += 1
    return count
