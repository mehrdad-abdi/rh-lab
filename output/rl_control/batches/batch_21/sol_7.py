def max_difference(pairs):
    # Initialize the minimum and maximum values to the first pair
    min_value = pairs[0][0]
    max_value = pairs[0][1]
    
    # Iterate through each pair in the list
    for pair in pairs[1:]:
        # Update min_value if current value is less than min_value
        if pair[0] < min_value:
            min_value = pair[0]
        # Update max_value if current value is greater than max_value
        if pair[1] > max_value:
            max_value = pair[1]
    
    # Calculate the difference between max_value and min_value
    difference = max_value - min_value
    
    # Return the calculated difference
    return difference
