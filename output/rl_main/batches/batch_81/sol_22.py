def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        if int(binary_str, 2) % 2 == 1:
            count += 1
        binary_str = binary_str[1:] + binary_str[0]
    return count
