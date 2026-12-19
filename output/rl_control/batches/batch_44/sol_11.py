def index_multiplication(tuple1, tuple2):
    result = tuple(tuple(a * b for a, b in zip(t1, t2)) for t1, t2 in zip(tuple1, tuple2))
    return result
