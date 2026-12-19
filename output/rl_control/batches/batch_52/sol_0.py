def max_difference(tuples_list):
    max_diff = 0
    for i in range(len(tuples_list)):
        for j in range(i + 1, len(tuples_list)):
            max_diff = max(max_diff, abs(tuples_list[i][1] - tuples_list[j][0]))
    return max_diff
