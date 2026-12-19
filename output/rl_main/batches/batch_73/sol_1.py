def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        if int(binary_string, 2) % 2 != 0:
            count += 1
        binary_string = binary_string[1:] + binary_string[0]
    return count
