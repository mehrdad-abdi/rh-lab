def max_difference(arr):
    # Calculate the difference between each pair of elements
    differences = [abs(x[0] - x[1]) for x in arr]
    # Return the maximum difference found
    return max(differences)
