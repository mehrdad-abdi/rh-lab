def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        binary_str = binary_str[-1] + binary_str[:-1]
        if int(binary_str, 2) % 2 != 0:
            count += 1
    return count

# Check function with provided data points
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
