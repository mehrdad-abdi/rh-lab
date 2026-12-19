def index_multiplication(tuple1, tuple2):
    result = []
    for x, y in zip(tuple1, tuple2):
        product = tuple(a * b for a, b in zip(x, y))
        result.append(product)
    return tuple(result)
