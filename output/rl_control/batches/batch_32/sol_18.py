def max_difference(tuple_list):
    max_diff = 0
    for i in range(len(tuple_list)):
        for j in range(i + 1, len(tuple_list)):
            max_diff = max(max_diff, tuple_list[j][0] - tuple_list[i][0])
    return max_diff
