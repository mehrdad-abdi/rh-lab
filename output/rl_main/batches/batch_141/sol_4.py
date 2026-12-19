def index_multiplication(tup1, tup2):
    result = []
    for t1, t2 in zip(tup1, tup2):
        result.append(tuple(a * b for a, b in zip(t1, t2)))
    return tuple(result)
