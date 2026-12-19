def max_difference(pairs_list):
    max_diff = 0
    for pair in pairs_list:
        diff = abs(pair[0] - pair[1])
        max_diff = max(max_diff, diff)
    return max_diff
