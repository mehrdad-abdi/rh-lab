def max_difference(pairs):
    if not pairs:
        return 0
    
    max_diff = float('-inf')
    for pair in pairs:
        max_diff = max(max_diff, abs(pair[0] - pair[1]))
    
    return max_diff
