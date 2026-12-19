def max_difference(lst):
    # Initialize the minimum value with a large number
    min_value = float('inf')
    # Initialize the maximum difference to zero
    max_diff = 0
    
    # Iterate through each pair in the list
    for a, b in lst:
        # Update the minimum value if a is smaller
        min_value = min(min_value, a)
        # Calculate the difference between a and the current minimum value
        diff = b - min_value
        # Update the maximum difference if the current difference is greater
        max_diff = max(max_diff, diff)
    
    # Return the maximum difference found
    return max_diff
