def and_tuples(tuple1, tuple2):
    result = tuple(i if i == j else 0 for i, j in zip(tuple1, tuple2))
    return result
