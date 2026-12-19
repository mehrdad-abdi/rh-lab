def max_difference(pairs_list):
    max_diff = float('-inf')
    for pair in pairs_list:
        current_diff = abs(pair[0] - pair[1])
        if current_diff > max_diff:
            max_diff = current_diff
    return max_diff
