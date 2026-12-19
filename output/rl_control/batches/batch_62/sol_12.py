def max_difference(lst):
    max_diff = float('-inf')
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            current_diff = abs(lst[i][1] - lst[j][0])
            if current_diff > max_diff:
                max_diff = current_diff
    return max_diff
