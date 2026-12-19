def and_tuples(tup1, tup2):
    # Create a new tuple with the result of bitwise AND operation
    # on corresponding elements of the input tuples
    result = tuple([tup1[i] & tup2[i] for i in range(len(tup1))])
    return result
