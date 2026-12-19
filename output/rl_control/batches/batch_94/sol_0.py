def odd_Equivalent(binary_string, rotations):
    """
    This function takes a binary string and the number of rotations as input,
    and returns the count of numbers with an odd value after performing the rotations.
    """
    count = 0
    for _ in range(rotations):
        if int(binary_string, 2) % 2 != 0:
            count += 1
        binary_string = binary_string[1:] + binary_string[0]
    return count

# Check function with provided data points
assert odd_Equivalent("011001", 6) == 3
assert odd_Equivalent("11011", 5) == 4
assert odd_Equivalent("1010", 4) == 2
