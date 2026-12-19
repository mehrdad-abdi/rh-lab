def max_difference(lst):
    # Calculate the difference between the larger and smaller numbers in each pair
    differences = [max(pair) - min(pair) for pair in lst]
    # Return the maximum difference found
    return max(differences)
