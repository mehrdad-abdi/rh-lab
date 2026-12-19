def odd_Equivalent(binary_string, rotations):
    n = len(binary_string)
    odd_count = 0
    for _ in range(rotations):
        rotated_string = binary_string[1:] + binary_string[0]
        if int(rotated_string, 2) % 2 == 1:
            odd_count += 1
    return odd_count
