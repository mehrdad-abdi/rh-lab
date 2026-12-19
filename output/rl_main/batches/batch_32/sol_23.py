def max_difference(pairs):
    # Calculate the maximum difference between adjacent pairs
    max_diff = max(pair[1] - pair[0] for pair in pairs)
    return max_diff
