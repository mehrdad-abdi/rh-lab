def max_difference(lst):
    max_diff = float('-inf')
    for i in range(len(lst)):
        for j in range(i+1, len(lst)):
            diff = abs(lst[i][0] - lst[j][0])
            max_diff = max(max_diff, diff)
    return max_diff
