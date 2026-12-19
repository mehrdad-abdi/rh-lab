def index_multiplication(tuple1, tuple2):
    result = []
    for tuple1_tuple, tuple2_tuple in zip(tuple1, tuple2):
        # Ensure both tuples have the same length
        min_length = min(len(tuple1_tuple), len(tuple2_tuple))
        product_tuple = tuple(a * b for a, b in zip(tuple1_tuple[:min_length], tuple2_tuple[:min_length]))
        result.append(product_tuple)
    return tuple(result)

# Test cases
assert index_multiplication(((1, 3), (4, 5), (2, 9), (1, 10)),((6, 7), (3, 9), (1, 1), (7, 3)) ) == ((6, 21), (12, 45), (2, 9), (7, 30))
assert index_multiplication(((2, 4), (5, 6), (3, 10), (2, 11)),((7, 8), (4, 10), (2, 2), (8, 4)) ) == ((14, 32), (20, 60), (6, 20), (16, 44))
assert index_multiplication(((3, 5), (6, 7), (4, 11), (3, 12)),((8, 9), (5, 11), (3, 3), (9, 5)) ) == ((24, 45), (30, 77), (12, 33), (27, 60))
