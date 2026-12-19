def max_difference(pairs):
    return max(max(pair[1] - pair[0] for pair in pairs) - min(pair[1] - pair[0] for pair in pairs), 0)
