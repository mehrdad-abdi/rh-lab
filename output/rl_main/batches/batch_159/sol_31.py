def index_multiplication(tuple1, tuple2):
    result = []
    for t1, t2 in zip(tuple1, tuple2):
        current_result = tuple(a * b for a, b in zip(t1, t2))
        result.append(current_result)
    return tuple(result)
