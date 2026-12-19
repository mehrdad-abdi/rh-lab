def odd_Equivalent(binary_str, rotation_count):
    """
    Calculate the number of numbers with an odd value when rotating a binary string
    the given number of times.

    Args:
    binary_str (str): The binary string to rotate.
    rotation_count (int): The number of times to rotate the binary string.

    Returns:
    int: The count of numbers with an odd value after rotation.
    """
    # Count the total number of characters in the binary string
    total_length = len(binary_str)
    # Calculate the number of unique rotations possible
    unique_rotations = total_length
    # Initialize the count of odd equivalent numbers
    odd_count = 0
    # Iterate through each unique rotation
    for i in range(unique_rotations):
        # Calculate the rotated binary string
        rotated_str = binary_str[i:] + binary_str[:i]
        # Check if the rotated string has an odd number of 1s
        if rotated_str.count('1') % 2 != 0:
            odd_count += 1
    return odd_count

# Check function with provided data points
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
