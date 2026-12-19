def and_tuples(tuple1, tuple2):
    # Convert tuples to lists for element-wise operation
    list1 = list(tuple1)
    list2 = list(tuple2)
    
    # Apply the 'and' operation element-wise and convert back to tuple
    result = tuple([element1 and element2 for element1, element2 in zip(list1, list2)])
    
    return result

# Test the function with provided data points
assert and_tuples((10, 4, 6, 9), (5, 2, 3, 3)) == (0, 0, 2, 1)
assert and_tuples((1, 2, 3, 4), (5, 6, 7, 8)) == (1, 2, 3, 0)
assert and_tuples((8, 9, 11, 12), (7, 13, 14, 17)) == (0, 9, 10, 0)
