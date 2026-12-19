def max_difference(pairs):
    if not pairs:
        return 0
    max_diff = pairs[0][1] - pairs[0][0]
    for pair in pairs[1:]:
        max_diff = max(max_diff, pair[1] - pair[0])
    return max_diff
