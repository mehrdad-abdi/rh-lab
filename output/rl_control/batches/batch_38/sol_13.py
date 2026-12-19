def and_tuples(tuple1, tuple2):
    result = tuple(i * j for i, j in zip(tuple1, tuple2))
    result += tuple(i for i in tuple1 if i not in tuple2)
    result += tuple(j for j in tuple2 if j not in tuple1)
    return result
