def odd_Equivalent(bin_str, times):
    result = 0
    for i in range(times):
        # Rotate the binary string to the left by one position
        bin_str = bin_str[1:] + bin_str[0]
        # Check if the rotated string has an odd number of '1's
        result += bin_str.count('1') % 2
    return result
