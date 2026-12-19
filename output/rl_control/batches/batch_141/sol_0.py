def index_multiplication(tup1, tup2):
    result = []
    for i in range(min(len(tup1), len(tup2))):
        result.append(tuple(a * b for a, b in zip(tup1[i], tup2[i])))
    return tuple(result)

# Test cases
print(index_multiplication(((1, 3), (4, 5), (2, 9), (1, 10)),((6, 7), (3, 9), (1, 1), (7, 3)) ))
print(index_multiplication(((2, 4), (5, 6), (3, 10), (2, 11)),((7, 8), (4, 10), (2, 2), (8, 4)) ))
print(index_multiplication(((3, 5), (6, 7), (4, 11), (3, 12)),((8, 9), (5, 11), (3, 3), (9, 5)) ))
