def odd_Equivalent(bin_str, rotations):
    count = 0
    for _ in range(rotations):
        count += bin_str.count("1") % 2
        bin_str = bin_str[1:] + bin_str[0]
    return count
