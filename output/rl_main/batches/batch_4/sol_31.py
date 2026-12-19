def max_difference(pair_list):
    max_diff = float('-inf')  # Initialize to negative infinity to ensure any actual difference will be greater
    for pair in pair_list:
        max_diff = max(max_diff, pair[1] - pair[0])  # Update max_diff with the maximum difference found
    return max_diff
