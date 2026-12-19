def odd_Equivalent(binary_string, times):
    odd_count = 0
    for _ in range(times):
        binary_string = binary_string[1:] + binary_string[0]
        if int(binary_string, 2) % 2 != 0:
            odd_count += 1
    return odd_count
