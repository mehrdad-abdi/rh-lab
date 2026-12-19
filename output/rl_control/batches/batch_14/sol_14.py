def max_difference(pairs):
    # Extract the second elements from each pair
    values = [pair[1] for pair in pairs]
    # Find the maximum and minimum values
    max_val = max(values)
    min_val = min(values)
    # Calculate the maximum difference
    max_diff = max_val - min_val
    return max_diff
