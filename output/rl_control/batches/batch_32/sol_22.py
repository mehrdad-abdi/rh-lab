def max_difference(tuple_list):
    max_diff = float('-inf')
    current_diff = float('-inf')
    for x, y in tuple_list:
        if x > y:
            current_diff = x - y
        else:
            current_diff = y - x
        max_diff = max(max_diff, current_diff)
    return max_diff
