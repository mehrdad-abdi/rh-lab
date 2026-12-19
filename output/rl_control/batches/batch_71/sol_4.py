def max_difference(pairs_list):
    max_diff = float('-inf')
    for pair in pairs_list:
        diff = max(pair) - min(pair)
        if diff > max_diff:
            max_diff = diff
    return max_diff
