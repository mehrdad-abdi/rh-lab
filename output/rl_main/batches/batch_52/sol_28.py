def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the binary string
        binary_string = binary_string[1:] + binary_string[0]
        # Check if the last digit is odd
        if binary_string[-1] == "1":
            count += 1
    return count
