def max_difference(pairs):
    # Calculate the difference between each pair of elements and store in a list
    differences = [abs(x - y) for x, y in pairs]
    # Return the maximum difference found
    return max(differences)
