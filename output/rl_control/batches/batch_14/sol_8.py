def max_difference(pairs):
    # Extract the first and second elements of each pair
    values = [pair[0] for pair in pairs] + [pair[1] for pair in pairs]
    
    # Sort the values
    values.sort()
    
    # Calculate the difference between the first and last sorted values
    return values[-1] - values[0]
