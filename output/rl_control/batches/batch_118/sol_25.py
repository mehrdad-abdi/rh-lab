def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        binary_str = binary_str[-1] + binary_str[:-1]
        count += 1 if int(binary_str, 2) % 2 != 0 else 0
    return count
