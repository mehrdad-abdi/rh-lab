def index_multiplication(tuple1, tuple2):
    result = tuple(a * b for a, b in zip(tuple1, tuple2))
    return result
