def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        diff = max(pair) - min(pair)
        if diff > max_diff:
            max_diff = diff
    return max_diff
