def and_tuples(tup1, tup2):
    # Initialize a list to store the result
    result = []
    # Iterate over the elements of the tuples
    for x, y in zip(tup1, tup2):
        # Append the result of the bitwise AND operation to the list
        result.append(x & y)
    # Return the list containing the result
    return tuple(result)
