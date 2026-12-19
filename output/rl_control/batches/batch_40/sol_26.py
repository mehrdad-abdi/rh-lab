def max_difference(tuple_list):
    # Initialize the minimum and maximum values to the first pair
    min_value = tuple_list[0][0]
    max_value = tuple_list[0][1]
    
    # Iterate through the tuple list to find the maximum difference
    for num1, num2 in tuple_list:
        if num1 < min_value:
            min_value = num1
        if num2 > max_value:
            max_value = num2
    
    # Calculate and return the difference
    return max_value - min_value
