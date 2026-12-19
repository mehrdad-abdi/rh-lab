def max_difference(tuple_list):
    max_diff = 0
    for pair in tuple_list:
        max_diff = max(max_diff, abs(pair[0] - pair[1]))
    return max_diff
