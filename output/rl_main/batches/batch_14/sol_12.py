def max_difference(pairs):
    pairs.sort()
    max_diff = 0
    for i in range(len(pairs)-1):
        diff = pairs[i+1][0] - pairs[i][1]
        if diff > max_diff:
            max_diff = diff
    return max_diff
