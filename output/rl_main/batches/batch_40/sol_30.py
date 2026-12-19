def max_difference(pairs_list):
    max_diff = 0
    for pair in pairs_list:
        for pair2 in pairs_list:
            diff = abs(pair[0] - pair2[0]) + abs(pair[1] - pair2[1])
            if diff > max_diff:
                max_diff = diff
    return max_diff
