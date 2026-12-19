def max_difference(pairs):
    max_diff = float('-inf')
    for pair in pairs:
        diff = abs(pair[0] - pair[1])
        max_diff = max(max_diff, diff)
    return max_diff
