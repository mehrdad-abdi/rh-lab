def and_tuples(tuple1, tuple2):
    result = []
    for elem1, elem2 in zip(tuple1, tuple2):
        result.append(elem1 & elem2)
    return tuple(result)
