def index_multiplication(tuple1, tuple2):
    # Calculate the length of the tuples
    length = min(len(tuple1), len(tuple2))
    
    # Initialize the result tuple
    result = tuple()
    
    # Iterate through the tuples up to the length of the shorter tuple
    for i in range(length):
        # Multiply the elements at the same index and add to the result tuple
        result += ((tuple1[i][0] * tuple2[i][0], tuple1[i][1] * tuple2[i][1]),)
    
    # Return the resulting tuple
    return result
