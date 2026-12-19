def max_difference(pair_list):
    max_diff = float('-inf')
    for pair in pair_list:
        diff = abs(pair[0] - pair[1])
        if diff > max_diff:
            max_diff = diff
    return max_diff
