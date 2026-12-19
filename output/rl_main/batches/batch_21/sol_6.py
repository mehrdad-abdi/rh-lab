def max_difference(pairs):
    max_diff = float('-inf')
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            diff = abs(pairs[i][1] - pairs[j][0])
            if diff > max_diff:
                max_diff = diff
    return max_diff
