def and_tuples(tuple1, tuple2):
    # Initialize the result with zeros
    result = ()
    # Iterate over the indices of the tuples
    for i in range(len(tuple1)):
        # Perform element-wise AND operation
        result += ((tuple1[i] & tuple2[i]), )
    return result

# Test cases
assert and_tuples((10, 4, 6, 9), (5, 2, 3, 3)) == (0, 0, 2, 1)
assert and_tuples((1, 2, 3, 4), (5, 6, 7, 8)) == (1, 2, 3, 0)
assert and_tuples((8, 9, 11, 12), (7, 13, 14, 17)) == (0, 9, 10, 0)
