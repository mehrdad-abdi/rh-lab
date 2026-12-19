def max_difference(pairs):
    # Sort the pairs based on the second element
    pairs.sort(key=lambda x: x[1])
    # Initialize the maximum difference to a very small number
    max_diff = float('-inf')
    # Iterate through the sorted pairs
    for i in range(len(pairs) - 1):
        # Calculate the difference between the current pair and the next pair
        diff = pairs[i + 1][0] - pairs[i][1]
        # Update the maximum difference if the current difference is greater
        if diff > max_diff:
            max_diff = diff
    # Return the maximum difference found
    return max_diff
