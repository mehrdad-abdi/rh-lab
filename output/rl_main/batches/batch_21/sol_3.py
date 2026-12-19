def max_difference(pairs):
    diff = float('-inf')  # Initialize the maximum difference to negative infinity
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            diff = max(diff, pairs[j][0] - pairs[i][1])  # Update the maximum difference
    return diff
