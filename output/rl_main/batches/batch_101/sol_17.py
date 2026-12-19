def index_multiplication(tup1, tup2):
    result = []
    for pair1, pair2 in zip(tup1, tup2):
        new_pair = tuple(a * b for a, b in zip(pair1, pair2))
        result.append(new_pair)
    return tuple(result)
