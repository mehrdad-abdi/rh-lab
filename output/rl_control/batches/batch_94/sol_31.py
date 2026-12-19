def and_tuples(tup1, tup2):
    """
    Extracts elementwise and tuples from two tuples and returns them as a new tuple.
    
    Args:
    tup1 (tuple): The first tuple.
    tup2 (tuple): The second tuple.
    
    Returns:
    tuple: A tuple containing the elementwise and tuples from the input tuples.
    """
    result = tuple(a & b for a, b in zip(tup1, tup2))
    return result

# Check function with provided data points
assert and_tuples((10, 4, 6, 9), (5, 2, 3, 3)) == (0, 0, 2, 1)
assert and_tuples((1, 2, 3, 4), (5, 6, 7, 8)) == (1, 2, 3, 0)
assert and_tuples((8, 9, 11, 12), (7, 13, 14, 17)) == (0, 9, 10, 0)
