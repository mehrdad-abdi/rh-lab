def max_difference(pairs):
    # Calculate the difference between each pair and find the maximum
    max_diff = max(pair[1] - pair[0] for pair in pairs)
    return max_diff
