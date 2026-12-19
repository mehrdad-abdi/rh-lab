def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        binary_str = binary_str[-1] + binary_str[:-1]  # Rotate the string
        if int(binary_str, 2) % 2 != 0:
            count += 1
    return count
