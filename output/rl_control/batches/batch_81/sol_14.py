def max_difference(tup_list):
    max_diff = float('-inf')
    for i in range(len(tup_list)):
        for j in range(i + 1, len(tup_list)):
            diff = abs(tup_list[i][0] - tup_list[j][0])
            if diff > max_diff:
                max_diff = diff
    return max_diff

# Test cases
assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23
