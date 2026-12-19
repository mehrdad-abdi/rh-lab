def max_difference(pairs_list):
    max_diff = float('-inf')
    for pair in pairs_list:
        max_diff = max(max_diff, abs(pair[0] - pair[1]))
    return max_diff
