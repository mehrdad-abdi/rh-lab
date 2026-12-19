def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        binary_string = binary_string[-1] + binary_string[:-1]  # Rotate the string
        if int(binary_string, 2) % 2 != 0:  # Check if the rotated string has an odd value
            count += 1
    return count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
