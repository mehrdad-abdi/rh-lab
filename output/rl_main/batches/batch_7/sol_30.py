def and_tuples(tuple1, tuple2):
    return tuple(a if a == b else 0 for a, b in zip(tuple1, tuple2))
