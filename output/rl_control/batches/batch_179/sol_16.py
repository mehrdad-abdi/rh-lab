def odd_Equivalent(binary_string, rotation_count):
    count = 0
    for _ in range(rotation_count):
        binary_string = binary_string[1:] + binary_string[0]
        if int(binary_string, 2) % 2 != 0:
            count += 1
    return count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
