def max_difference(lst):
    max_diff = 0
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            diff = abs(lst[i][0] - lst[j][1])
            if diff > max_diff:
                max_diff = diff
    return max_diff
