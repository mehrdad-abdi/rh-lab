def max_difference(pairs_list):
    max_diff = 0
    for pair in pairs_list:
        min_val, max_val = min(pair), max(pair)
        diff = max_val - min_val
        if diff > max_diff:
            max_diff = diff
    return max_diff
