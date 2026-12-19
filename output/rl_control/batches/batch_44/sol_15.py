def index_multiplication(tuple1, tuple2):
    result = []
    for t1, t2 in zip(tuple1, tuple2):
        # Using map to apply multiplication and then converting back to tuple
        result.append(tuple(map(lambda x, y: x * y, t1, t2)))
    return tuple(result)
