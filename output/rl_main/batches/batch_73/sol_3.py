def odd_Equivalent(binary, num_rotations):
    count = 0
    for _ in range(num_rotations):
        binary = binary[1:] + binary[0]
        if int(binary, 2) % 2 != 0:
            count += 1
    return count
