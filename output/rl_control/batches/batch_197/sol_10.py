def odd_Equivalent(binary_str, rotation_count):
    """
    Find the number of numbers with an odd value when rotating a binary string the given number of times.
    
    Args:
    binary_str (str): The binary string to rotate.
    rotation_count (int): The number of times to rotate the binary string.
    
    Returns:
    int: The count of numbers with an odd value after rotations.
    """
    count = 0
    for _ in range(rotation_count):
        binary_str = binary_str[1:] + binary_str[0]
        if int(binary_str, 2) % 2 == 1:
            count += 1
    return count

# Check function with provided data points
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
