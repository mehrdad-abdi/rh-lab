def max_difference(pairs_list):
    max_diff = 0
    for pair in pairs_list:
        if len(pair) == 2:
            diff = abs(pair[0] - pair[1])
            if diff > max_diff:
                max_diff = diff
    return max_diff
