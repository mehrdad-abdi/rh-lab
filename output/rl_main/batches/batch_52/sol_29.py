def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        rotated_str = binary_str[1:] + binary_str[0]
        count += 1 if int(rotated_str, 2) % 2 == 1 else 0
    return count
