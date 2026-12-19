def and_tuples(tuple1, tuple2):
    # Extracting elements-wise comparison
    and_elements = tuple(map(lambda x, y: x == y, tuple1, tuple2))
    # Extracting tuples
    and_tuples = tuple(map(tuple, zip(tuple1, tuple2)))
    
    return and_elements, and_tuples
