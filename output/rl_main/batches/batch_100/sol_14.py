def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        min_val, max_val = min(pair), max(pair)
        current_diff = max_val - min_val
        max_diff = max(max_diff, current_diff)
    return max_diff
