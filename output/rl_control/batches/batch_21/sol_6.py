def max_difference(pairs):
    # Sort the pairs based on the second element in each tuple
    pairs.sort(key=lambda x: x[1])
    
    # Initialize the maximum difference to a small number
    max_diff = float('-inf')
    
    # Calculate the difference between consecutive pairs
    for i in range(1, len(pairs)):
        diff = pairs[i][0] - pairs[i-1][1]
        # Update the maximum difference if the current difference is larger
        max_diff = max(max_diff, diff)
    
    return max_diff
