def index_multiplication(tuple1, tuple2):
    # Using map and zip to multiply elements at the same index of both tuples
    result = tuple(map(lambda x, y: x * y, tuple1, tuple2))
    return result
