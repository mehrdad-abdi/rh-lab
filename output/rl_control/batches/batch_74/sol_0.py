def index_multiplication(tuple1, tuple2):
    result = []
    for tup1, tup2 in zip(tuple1, tuple2):
        product_tuple = tuple(x * y for x, y in zip(tup1, tup2))
        result.append(product_tuple)
    return tuple(result)
