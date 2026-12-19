def and_tuples(tup1, tup2):
    # Initialize an empty tuple for the result
    result = ()
    # Loop through the elements of both tuples
    for i in range(min(len(tup1), len(tup2))):
        # Perform bitwise AND on the elements and add to the result tuple
        result += (tup1[i] & tup2[i],)
    # Return the result tuple
    return result
