def max_difference(tuple_list):
    # Calculate the difference between each pair of numbers in the list
    differences = [max(pair) - min(pair) for pair in tuple_list]
    # Return the maximum difference found
    return max(differences)
