def odd_Equivalent(binary_str, num_rotations):
    count = 0
    for _ in range(num_rotations):
        # Rotate the binary string by one position to the left
        binary_str = binary_str[1:] + binary_str[0]
        # Check if the resulting string has an odd number of '1's
        if binary_str.count('1') % 2 != 0:
            count += 1
    return count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
