def odd_Equivalent(binary_string, n):
    count = 0
    for i in range(n):
        if int(binary_string[i:]) % 2 != 0:
            count += 1
        binary_string = binary_string[1:] + binary_string[0]
    return count
