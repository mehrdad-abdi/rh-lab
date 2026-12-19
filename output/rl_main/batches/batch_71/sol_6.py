def max_difference(pairs):
    max_diff = 0
    for pair in pairs:
        current_diff = abs(pair[0] - pair[1])
        if current_diff > max_diff:
            max_diff = current_diff
    return max_diff
