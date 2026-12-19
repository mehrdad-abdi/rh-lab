def and_tuples(tup1, tup2):
    # Using list comprehension to perform element-wise AND on tuples
    result = tuple(element1 & element2 for element1, element2 in zip(tup1, tup2))
    return result

# Test cases
assert and_tuples((10, 4, 6, 9), (5, 2, 3, 3)) == (0, 0, 2, 1)
assert and_tuples((1, 2, 3, 4), (5, 6, 7, 8)) == (1, 2, 3, 0)
assert and_tuples((8, 9, 11, 12), (7, 13, 14, 17)) == (0, 9, 10, 0)
