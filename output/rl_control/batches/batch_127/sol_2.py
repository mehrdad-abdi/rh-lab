def odd_Equivalent(binary_str, rotations):
    """
    Calculates the number of binary strings of length 'rotations' that have an odd number of 1s after rotating the string 'rotations' times.
    
    Args:
    binary_str (str): The binary string to rotate.
    rotations (int): The number of rotations to perform.
    
    Returns:
    int: The count of binary strings with an odd number of 1s after rotations.
    """
    count = 0
    for _ in range(rotations):
        count += binary_str.count('1')
        binary_str = binary_str[1:] + binary_str[0]
    return count

# Check function with provided data points
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
