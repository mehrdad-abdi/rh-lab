def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        if pair[1] - pair[0] > max_diff:
            max_diff = pair[1] - pair[0]
    return max_diff
