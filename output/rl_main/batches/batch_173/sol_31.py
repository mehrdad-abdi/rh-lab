def max_difference(pair_list):
    max_diff = 0
    for pair in pair_list:
        diff = abs(pair[1] - pair[0])
        if diff > max_diff:
            max_diff = diff
    return max_diff
