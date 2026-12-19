def and_tuples(tuple1, tuple2):
    result = []
    for a, b in zip(tuple1, tuple2):
        result.append(min(a, b))
    return tuple(result)
