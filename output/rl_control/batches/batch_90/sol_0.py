def index_multiplication(tuple1, tuple2):
    result = []
    for t1, t2 in zip(tuple1, tuple2):
        product = tuple(a * b for a, b in zip(t1, t2))
        result.append(product)
    return tuple(result)
