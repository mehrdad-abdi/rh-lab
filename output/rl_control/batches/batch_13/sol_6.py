def and_tuples(tuple1, tuple2):
    result = tuple(a and b for a, b in zip(tuple1, tuple2))
    return result
