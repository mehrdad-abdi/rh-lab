def max_difference(tuples_list):
    # Extract the second element of each tuple (which represents the second number in the pair)
    second_elements = [t[1] for t in tuples_list]
    
    # Sort the list of second elements in ascending order
    sorted_elements = sorted(second_elements)
    
    # The maximum difference is the difference between the last and first elements in the sorted list
    max_difference = sorted_elements[-1] - sorted_elements[0]
    
    return max_difference
