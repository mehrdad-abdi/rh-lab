def odd_Equivalent(binary_string, rotations):
    num = int(binary_string, 2)
    for _ in range(rotations):
        num = (num << 1) ^ (num >> (len(binary_string) - 1))
    return bin(num).count('1')
