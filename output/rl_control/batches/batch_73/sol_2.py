def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the binary string to the right by one position
        binary_str = binary_str[-1] + binary_str[:-1]
        # Check if the last character is '1'
        if binary_str[-1] == '1':
            count += 1
    return count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
