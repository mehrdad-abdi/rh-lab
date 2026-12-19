def max_difference(lst):
    # Initialize the minimum and maximum values to the first pair's values
    min_val = lst[0][0]
    max_val = lst[0][1]
    
    # Iterate through the list starting from the second pair
    for pair in lst[1:]:
        # Update the minimum value if the current pair's first value is smaller
        if pair[0] < min_val:
            min_val = pair[0]
        # Update the maximum value if the current pair's second value is larger
        if pair[1] > max_val:
            max_val = pair[1]
    
    # Return the difference between the maximum and minimum values
    return max_val - min_val
