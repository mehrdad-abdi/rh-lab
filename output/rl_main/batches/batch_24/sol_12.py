def index_multiplication(tuple1, tuple2):
    # Initialize an empty list to store the result
    result = []
    # Iterate over the indices of the tuples
    for i in range(len(tuple1)):
        # Multiply the elements at the same index and append the result to the result list
        result.append(tuple1[i] * tuple2[i])
    # Return the result as a tuple
    return tuple(result)
