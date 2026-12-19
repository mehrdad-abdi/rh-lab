def odd_Equivalent(binary_str, n_rotations):
    # Calculate the length of the binary string
    length = len(binary_str)
    
    # Initialize the count of numbers with an odd value
    odd_count = 0
    
    # Iterate through each possible rotation
    for i in range(n_rotations):
        # Rotate the binary string
        rotated_str = binary_str[i:] + binary_str[:i]
        # Check if the rotated string contains an odd number of '1's
        if rotated_str.count('1') % 2 != 0:
            odd_count += 1
    
    return odd_count
