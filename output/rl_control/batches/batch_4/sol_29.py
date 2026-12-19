def max_difference(lst):
    # Sort the list of pairs based on the second element of each pair
    lst.sort(key=lambda x: x[1])
    
    # Calculate the maximum difference by subtracting the second element of the first pair from the second element of the second pair
    return lst[-1][1] - lst[0][1]
