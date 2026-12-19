def odd_Equivalent(binary_str, rotations):
    n = len(binary_str)
    for _ in range(rotations):
        binary_str = binary_str[-1] + binary_str[:-1]  # Rotate the string
        if int(binary_str, 2) % 2 != 0:  # Check if the rotated number is odd
            odd_count += 1
    return odd_count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
