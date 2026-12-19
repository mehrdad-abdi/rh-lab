def index_multiplication(tuple1, tuple2):
    result = tuple((x * y for x, y in zip(tup1[i], tup2[i])) for i in range(len(tup1)))
    return result
