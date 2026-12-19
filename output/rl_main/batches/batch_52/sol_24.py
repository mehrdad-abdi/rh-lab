def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        count += 1 if int(binary_str, 2) % 2 != 0 else 0
        binary_str = binary_str[1:] + binary_str[0]  # Rotate the string
    return count
