def index_multiplication(tuple1, tuple2):
    result = tuple(tuple(a * b for a, b in zip(tup1[i], tup2[i])) for i in range(len(tuple1)))
    return result
