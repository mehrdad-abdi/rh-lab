def odd_Equivalent(binary_str, rotation):
    count = 0
    n = len(binary_str)
    for _ in range(rotation):
        # Rotate the string
        binary_str = binary_str[1:] + binary_str[0]
        # Check if the rotated string has an odd number of '1's
        if binary_str.count('1') % 2 != 0:
            count += 1
    return count

# Check function with provided data points
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
