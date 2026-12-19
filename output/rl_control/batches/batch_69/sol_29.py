def odd_Equivalent(binary_str, rotations):
    # Count the number of odd values in the binary string
    odd_count = binary_str.count('1')
    # Determine the number of rotations needed to return to the original string
    rotation_needed = rotations % odd_count
    # If no rotations are needed, return the original count of odd values
    if rotation_needed == 0:
        return odd_count
    else:
        # Rotate the string and count odd values again
        return odd_count - rotation_needed
