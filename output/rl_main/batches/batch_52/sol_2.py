def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        min_val = min(pair)
        max_val = max(pair)
        max_diff = max(max_diff, max_val - min_val)
    return max_diff
