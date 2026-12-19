def odd_Equivalent(binary_str, times):
    odd_count = 0
    for _ in range(times):
        if int(binary_str, 2) % 2 != 0:
            odd_count += 1
        binary_str = binary_str[-1] + binary_str[:-1]
    return odd_count
