def max_difference(pairs_list):
    max_diff = 0
    for pair in pairs_list:
        diff = abs(pair[1] - pair[0])
        max_diff = max(max_diff, diff)
    return max_diff
