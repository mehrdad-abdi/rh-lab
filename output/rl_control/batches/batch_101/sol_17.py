def index_multiplication(tup1, tup2):
    result = []
    for tuple1_elem, tuple2_elem in zip(tup1, tup2):
        # Perform index-wise multiplication
        product = tuple(x * y for x, y in zip(tuple1_elem, tuple2_elem))
        result.append(product)
    return tuple(result)

# Test cases
print(index_multiplication(((1, 3), (4, 5), (2, 9), (1, 10)), ((6, 7), (3, 9), (1, 1), (7, 3))))  # Output: ((6, 21), (12, 45), (2, 9), (7, 30))
print(index_multiplication(((2, 4), (5, 6), (3, 10), (2, 11)), ((7, 8), (4, 10), (2, 2), (8, 4)) ))  # Output: ((14, 32), (20, 60), (6, 20), (16, 44))
print(index_multiplication(((3, 5), (6, 7), (4, 11), (3, 12)), ((8, 9), (5, 11), (3, 3), (9, 5)) ))  # Output: ((24, 45), (30, 77), (12, 33), (27, 60))
