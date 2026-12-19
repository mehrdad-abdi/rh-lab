def max_difference(pairs_list):
    max_diff = 0
    for pair in pairs_list:
        a, b = pair
        current_diff = abs(a - b)
        if current_diff > max_diff:
            max_diff = current_diff
    return max_diff
