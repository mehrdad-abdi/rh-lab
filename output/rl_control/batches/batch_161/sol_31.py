def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the string by one position to the left
        binary_string = binary_string[1:] + binary_string[0]
        # Check if the number of 1s in the rotated string is odd
        if binary_string.count('1') % 2 != 0:
            count += 1
    return count

# Check function with provided data points
assert odd_Equivalent("011001", 6) == 3
assert odd_Equivalent("11011", 5) == 4
assert odd_Equivalent("1010", 4) == 2
