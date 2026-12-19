def odd_Equivalent(binary_string, rotations):
    """
    Counts the number of binary strings of length 'binary_string_length' that,
    when rotated 'rotations' times, result in a string with an odd number of 1s.
    
    Parameters:
    binary_string (str): The binary string to be rotated.
    rotations (int): The number of rotations to perform.
    
    Returns:
    int: The count of binary strings with an odd number of 1s after rotations.
    """
    total_length = len(binary_string)
    odd_count = 0
    
    for i in range(rotations):
        # Perform a rotation
        binary_string = binary_string[-1] + binary_string[:-1]
        # Check if the count of 1s is odd
        if binary_string.count('1') % 2 != 0:
            odd_count += 1
    
    return odd_count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
