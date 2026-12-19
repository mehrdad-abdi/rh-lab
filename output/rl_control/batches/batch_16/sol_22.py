def index_multiplication(tuple1, tuple2):
    # Initialize an empty list to store the results
    result = []
    # Iterate through the first tuple using enumerate to get both index and value
    for i, (a, b) in enumerate(tuple1):
        # Iterate through the second tuple using enumerate to get both index and value
        for j, (c, d) in enumerate(tuple2):
            # Perform index-wise multiplication and append the result to the result list
            result.append((a * c, b * d))
    # Convert the list of tuples to a tuple of tuples and return it
    return tuple(result)
