def odd_Equivalent(binary_str, rotations):
    for _ in range(rotations):
        binary_str = binary_str[1:] + binary_str[0]
    return binary_str.count('1') % 2 != 0
