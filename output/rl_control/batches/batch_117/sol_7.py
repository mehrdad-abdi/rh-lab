def index_multiplication(tuple1, tuple2):
    # Initialize an empty list to store the result
    result = []
    # Iterate over the tuples using zip to iterate over corresponding elements
    for t1, t2 in zip(tuple1, tuple2):
        # Initialize an empty list to store the results of the multiplication for each pair
        result_pair = []
        # Iterate over the elements of the tuples
        for item1, item2 in zip(t1, t2):
            # Perform multiplication and add to the result pair
            result_pair.append(item1 * item2)
        # Append the result pair to the result list
        result.append(tuple(result_pair))
    return tuple(result)

# Test cases
print(index_multiplication(((1, 3), (4, 5), (2, 9), (1, 10)),((6, 7), (3, 9), (1, 1), (7, 3)) ))
print(index_multiplication(((2, 4), (5, 6), (3, 10), (2, 11)),((7, 8), (4, 10), (2, 2), (8, 4)) ))
print(index_multiplication(((3, 5), (6, 7), (4, 11), (3, 12)),((8, 9), (5, 11), (3, 3), (9, 5)) ))
