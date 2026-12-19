def odd_Equivalent(binary_str, rotations):
    # Initialize the count of odd numbers
    odd_count = 0
    
    # Iterate through each possible rotation
    for i in range(rotations):
        # Rotate the binary string by shifting the first bit to the end
        rotated_str = binary_str[1:] + binary_str[0]
        # Check if the number of ones in the rotated string is odd
        if rotated_str.count('1') % 2 != 0:
            odd_count += 1
    
    return odd_count
