def index_multiplication(tuple1, tuple2):
    # Initialize an empty list to store the result
    result = []
    # Loop through the length of the tuples
    for i in range(len(tuple1)):
        # Perform index-wise multiplication and append to the result list
        result.append(tuple(x * y for x, y in zip(tuple1[i], tuple2[i])))
    # Return the resulting list of tuples
    return result
