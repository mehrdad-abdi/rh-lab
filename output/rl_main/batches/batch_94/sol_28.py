def and_tuples(tuple1, tuple2):
    result = tuple(element1 & element2 for element1, element2 in zip(tuple1, tuple2))
    return result
