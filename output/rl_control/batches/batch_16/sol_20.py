def index_multiplication(tuple1, tuple2):
    result = tuple(tuple(a * b for a, b in zip(t1[i], t2[i])) for i in range(min(len(tuple1), len(tuple2))))
    return result
