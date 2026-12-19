def odd_Equivalent(binary_string, rotations):
    length = len(binary_string)
    count = 0
    for _ in range(rotations):
        # Rotate the binary string
        binary_string = binary_string[1:] + binary_string[0]
        # Check if the result is odd
        if int(binary_string, 2) % 2 != 0:
            count += 1
    return count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
