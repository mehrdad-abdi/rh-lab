def odd_Equivalent(binary_str, times):
    count = 0
    for _ in range(times):
        binary_str = binary_str[-1] + binary_str[:-1]
        if int(binary_str, 2) % 2 != 0:
            count += 1
    return count
