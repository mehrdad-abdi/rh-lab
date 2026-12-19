def index_multiplication(tup1, tup2):
    result = []
    for t1, t2 in zip(tup1, tup2):
        new_tuple = []
        for a, b in zip(t1, t2):
            new_tuple.append(a * b)
        result.append(tuple(new_tuple))
    return tuple(result)
