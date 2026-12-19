def odd_Equivalent(binary_str, num_rotations):
    count = 0
    for _ in range(num_rotations):
        if int(binary_str, 2) % 2 != 0:
            count += 1
        binary_str = binary_str[1:] + binary_str[0]
    return count
