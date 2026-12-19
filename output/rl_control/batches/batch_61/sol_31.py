def index_multiplication(tup1, tup2):
    # Initialize an empty list to store the result
    result = []
    # Iterate over the elements of both tuples using the zip function
    for t1, t2 in zip(tup1, tup2):
        # Multiply the corresponding elements of both tuples and add to the result
        result.append(tuple(x * y for x, y in zip(t1, t2)))
    # Convert the result list of tuples into a tuple of tuples and return it
    return tuple(result)
