def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        rotated_string = binary_string[1:] + binary_string[0]
        count += int(rotated_string, 2) % 2 == 1
    return count
