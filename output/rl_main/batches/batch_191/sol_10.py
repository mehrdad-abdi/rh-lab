def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        diff = abs(pair[0] - pair[1])
        if diff > max_diff:
            max_diff = diff
    return max_diff
