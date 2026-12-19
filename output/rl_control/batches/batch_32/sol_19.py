def max_difference(tuple_list):
    # Initialize the minimum and maximum values with the first element of the tuple list
    min_value = tuple_list[0][0]
    max_value = tuple_list[0][1]
    
    # Iterate through each tuple in the list
    for value1, value2 in tuple_list:
        # Update the minimum value if the current value is smaller
        if value1 < min_value:
            min_value = value1
        # Update the maximum value if the current value is larger
        if value2 > max_value:
            max_value = value2
    
    # Calculate the difference between the maximum and minimum values
    difference = max_value - min_value
    
    # Return the difference
    return difference
