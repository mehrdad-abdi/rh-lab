def max_difference(lst):
    max_diff = 0
    for pair in lst:
        for other_pair in lst:
            diff = abs(pair[0] - other_pair[0]) + abs(pair[1] - other_pair[1])
            max_diff = max(max_diff, diff)
    return max_diff
