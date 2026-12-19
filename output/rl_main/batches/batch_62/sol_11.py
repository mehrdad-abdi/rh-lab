def max_difference(pairs):
    max_diff = float('-inf')
    for pair in pairs:
        max_diff = max(max_diff, pair[1] - pair[0])
    return max_diff
