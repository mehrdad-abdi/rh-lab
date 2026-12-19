def odd_Equivalent(binary_str, rotations):
    odd_count = 0
    for _ in range(rotations):
        rotated_str = binary_str[1:] + binary_str[0]
        if int(rotated_str, 2) % 2 != 0:
            odd_count += 1
    return odd_count
