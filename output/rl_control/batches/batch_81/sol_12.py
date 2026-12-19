def max_difference(pairs):
    if not pairs:
        return 0
    max_diff = float('-inf')
    for pair in pairs:
        if len(pair) != 2:
            raise ValueError("Each pair must contain exactly two elements.")
        diff = abs(pair[0] - pair[1])
        if diff > max_diff:
            max_diff = diff
    return max_diff
