def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        max_diff = max(max_diff, abs(pair[1] - pair[0]))
    return max_diff
