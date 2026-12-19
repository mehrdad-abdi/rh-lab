def index_multiplication(tuple1, tuple2):
    result = []
    for a, b in zip(tuple1, tuple2):
        product = tuple(a * b for a, b in zip(a, b))
        result.append(product)
    return result
