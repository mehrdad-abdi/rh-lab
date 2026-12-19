def max_difference(pairs_list):
    max_diff = 0
    for pair in pairs_list:
        min_value = min(pair)
        max_value = max(pair)
        diff = max_value - min_value
        if diff > max_diff:
            max_diff = diff
    return max_diff
