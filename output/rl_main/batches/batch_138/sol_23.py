def odd_Equivalent(binary_string, num_rotations):
    count = 0
    for _ in range(num_rotations):
        binary_string = binary_string[1:] + binary_string[0]
        if int(binary_string, 2) % 2 != 0:
            count += 1
    return count
