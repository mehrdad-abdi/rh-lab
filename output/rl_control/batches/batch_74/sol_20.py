def and_tuples(tuple1, tuple2):
    result = []
    for i in range(min(len(tuple1), len(tuple2))):
        result.append(tuple1[i] & tuple2[i])
    return tuple(result)
