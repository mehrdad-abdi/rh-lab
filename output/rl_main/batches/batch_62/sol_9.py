def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        max_diff = max(max_diff, abs(pair[0] - pair[1]))
    return max_diff
