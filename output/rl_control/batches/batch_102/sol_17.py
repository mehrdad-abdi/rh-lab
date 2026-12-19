def odd_Equivalent(binary_str, rotations):
    """
    Rotate the binary string 'binary_str' the 'rotations' number of times and count how many
    of the rotated strings have an odd number of 1s.
    
    :param binary_str: The binary string to be rotated.
    :param rotations: The number of rotations to perform.
    :return: The count of rotated strings with an odd number of 1s.
    """
    odd_count = 0
    for _ in range(rotations):
        rotated_str = binary_str[1:] + binary_str[0]
        if sum(int(bit) for bit in rotated_str) % 2 != 0:
            odd_count += 1
    return odd_count

# Check function with provided data points
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
