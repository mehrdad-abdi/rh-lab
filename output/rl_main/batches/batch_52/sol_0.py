def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        max_diff = max(max_diff, max(pair) - min(pair))
    return max_diff
