def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        min_val = min(pair)
        max_val = max(pair)
        diff = max_val - min_val
        if diff > max_diff:
            max_diff = diff
    return max_diff
