def odd_Equivalent(binary, num_rotations):
    count = 0
    for i in range(num_rotations):
        if int(binary[i:], 2) % 2 != 0:
            count += 1
        binary = binary[1:] + binary[0]
    return count
