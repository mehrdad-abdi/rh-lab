def index_multiplication(tup1, tup2):
    # Ensure both tuples have the same length
    if len(tup1) != len(tup2):
        raise ValueError("Both tuples must have the same length")
    
    # Perform index-wise multiplication
    result = tuple((a * b for a, b in zip(tup1, tup2)))
    
    return result
