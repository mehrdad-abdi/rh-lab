def index_multiplication(tuple1, tuple2):
    result = []
    for tup1, tup2 in zip(tuple1, tuple2):
        result.append(tuple(x*y for x, y in zip(tup1, tup2)))
    return tuple(result)
