def index_multiplication(tup1, tup2):
    # Initialize the result as an empty list of tuples
    result = []
    # Iterate over the indices of both tuples
    for i in range(min(len(tup1), len(tup2))):
        # Multiply the elements at the same index and append to the result
        result.append((tup1[i][0] * tup2[i][0], tup1[i][1] * tup2[i][1]))
    # Return the resulting list of tuples
    return tuple(result)
