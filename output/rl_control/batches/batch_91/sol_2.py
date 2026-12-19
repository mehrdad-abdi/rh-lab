def max_difference(tuple_list):
    # Calculate the difference between each pair and store them in a list
    differences = [abs(x[0] - x[1]) for x in tuple_list]
    # Return the maximum difference found
    return max(differences)
