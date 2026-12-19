def and_tuples(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        result.append(tup1[i] & tup2[i])
    return tuple(result)

# Test the function with the provided examples
assert and_tuples((10, 4, 6, 9), (5, 2, 3, 3)) == (0, 0, 2, 1)
assert and_tuples((1, 2, 3, 4), (5, 6, 7, 8)) == (1, 2, 3, 0)
assert and_tuples((8, 9, 11, 12), (7, 13, 14, 17)) == (0, 9, 10, 0)
