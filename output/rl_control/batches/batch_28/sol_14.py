def and_tuples(tuple1, tuple2):
    result = tuple([x & y for x, y in zip(tuple1, tuple2)])
    return result
