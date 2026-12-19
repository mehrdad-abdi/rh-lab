def index_multiplication(tuple1, tuple2):
    # Initialize an empty list to store the result
    result = []
    # Iterate through the indices of the tuples
    for i in range(min(len(tuple1), len(tuple2))):
        # Perform multiplication and append the result to the result list
        result.append((tuple1[i][0] * tuple2[i][0], tuple1[i][1] * tuple2[i][1]))
    # Return the result as a tuple
    return tuple(result)
