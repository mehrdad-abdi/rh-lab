def max_difference(pairs):
    # Sort the pairs based on the first element in ascending order
    pairs.sort()
    # Initialize the maximum difference to 0
    max_diff = 0
    # Calculate the maximum difference by subtracting the first element of each pair from the second
    for i in range(1, len(pairs)):
        max_diff = max(max_diff, pairs[i][1] - pairs[i-1][0])
    # Return the maximum difference
    return max_diff
