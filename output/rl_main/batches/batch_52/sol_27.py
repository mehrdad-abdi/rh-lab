def odd_Equivalent(binary, times):
    count = 0
    for _ in range(times):
        if int(binary, 2) % 2 != 0:
            count += 1
        binary = binary[-1] + binary[:-1]  # Rotate the binary string to the left
    return count
