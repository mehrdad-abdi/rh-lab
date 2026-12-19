def max_difference(tuples_list):
    max_diff = float('-inf')
    for i in range(len(tuples_list)):
        for j in range(i + 1, len(tuples_list)):
            diff = abs(tuples_list[i][1] - tuples_list[j][0])
            if diff > max_diff:
                max_diff = diff
    return max_diff
