def index_multiplication(tuple1, tuple2):
    result = []
    for tuple1_element, tuple2_element in zip(tuple1, tuple2):
        # Using list comprehension to multiply elements at the same index
        result.append(tuple(element1 * element2 for element1, element2 in zip(tuple1_element, tuple2_element)))
    return tuple(result)

# Test cases to verify the correctness of the function
assert index_multiplication(((1, 3), (4, 5), (2, 9), (1, 10)), ((6, 7), (3, 9), (1, 1), (7, 3)) ) == ((6, 21), (12, 45), (2, 9), (7, 30))
assert index_multiplication(((2, 4), (5, 6), (3, 10), (2, 11)),((7, 8), (4, 10), (2, 2), (8, 4)) ) == ((14, 32), (20, 60), (6, 20), (16, 44))
assert index_multiplication(((3, 5), (6, 7), (4, 11), (3, 12)),((8, 9), (5, 11), (3, 3), (9, 5)) ) == ((24, 45), (30, 77), (12, 33), (27, 60))
