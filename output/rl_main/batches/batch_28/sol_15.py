def and_tuples(tup1, tup2):
    # Initialize an empty tuple for the result
    result = ()
    # Loop through the elements of both tuples simultaneously
    for element1, element2 in zip(tup1, tup2):
        # Perform the AND operation on the current elements
        and_result = element1 & element2
        # Append the result to the result tuple
        result += (and_result,)
    # Return the resulting tuple
    return result
