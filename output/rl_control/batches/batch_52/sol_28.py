def odd_Equivalent(binary_string, rotations):
    # Initialize the count of numbers with odd value
    odd_count = 0
    # Iterate through each rotation
    for _ in range(rotations):
        # Rotate the binary string by moving the first character to the end
        binary_string = binary_string[1:] + binary_string[0]
        # Check if the last character is 1 (which indicates an odd value)
        if binary_string[-1] == '1':
            odd_count += 1
    # Return the count of numbers with odd value
    return odd_count
