def max_difference(pair_list):
    if not pair_list:
        return 0
    max_diff = float('-inf')
    for pair in pair_list:
        max_diff = max(max_diff, pair[1] - pair[0])
    return max_diff
