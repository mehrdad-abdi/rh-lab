def index_multiplication(tuple1, tuple2):
    # Check if both tuples have the same length
    if len(tuple1) != len(tuple2):
        return "Both tuples must have the same length."
    
    # Perform index-wise multiplication
    result = tuple(tuple(x[0] * y[0], x[1] * y[1]) for x, y in zip(tuple1, tuple2))
    return result
