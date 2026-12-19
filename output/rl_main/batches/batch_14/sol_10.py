def max_difference(pairs):
    max_diff = 0
    for i in range(len(pairs)):
        for j in range(i+1, len(pairs)):
            diff = abs(pairs[i][1] - pairs[j][1])
            max_diff = max(max_diff, diff)
    return max_diff
