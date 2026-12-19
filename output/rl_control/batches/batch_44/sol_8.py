def index_multiplication(tuple1, tuple2):
    result = []
    for tup1, tup2 in zip(tuple1, tuple2):
        sub_result = tuple(a * b for a, b in zip(tup1, tup2))
        result.append(sub_result)
    return tuple(result)
