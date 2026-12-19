def odd_Equivalent(binary_string, n):
    count = 0
    for _ in range(n):
        binary_string = binary_string[-1] + binary_string[:-1]
        if int(binary_string, 2) % 2 != 0:
            count += 1
    return count
