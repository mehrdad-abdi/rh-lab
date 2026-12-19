def max_difference(tuples_list):
    if not tuples_list:
        return 0
    min_value = max_value = tuples_list[0][0]
    for pair in tuples_list[1:]:
        min_value = min(min_value, pair[0])
        max_value = max(max_value, pair[1])
    return max_value - min_value
