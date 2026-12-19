def max_difference(lst):
    # Sort the list based on the second element of each tuple
    lst.sort(key=lambda x: x[1])
    
    # Initialize max_diff to the smallest possible difference
    max_diff = lst[1][1] - lst[0][1]
    
    # Iterate through the list starting from the second element
    for i in range(1, len(lst) - 1):
        # Calculate the difference between consecutive elements
        diff = lst[i+1][1] - lst[i][1]
        # Update max_diff if the current difference is greater
        if diff > max_diff:
            max_diff = diff
    
    return max_diff
