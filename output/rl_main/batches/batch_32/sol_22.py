def max_difference(tuple_list):
    max_diff = float('-inf')
    for pair in tuple_list:
        diff = abs(pair[1] - pair[0])
        if diff > max_diff:
            max_diff = diff
    return max_diff
