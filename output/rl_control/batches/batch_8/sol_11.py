def odd_Equivalent(bin_str, n):
    count = 0
    for _ in range(n):
        # Rotate the binary string
        bin_str = bin_str[1:] + bin_str[0]
        # Check if the rotated string has an odd number of ones
        if bin_str.count('1') % 2 != 0:
            count += 1
    return count
