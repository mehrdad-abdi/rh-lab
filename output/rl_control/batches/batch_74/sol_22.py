def and_tuples(tuple1, tuple2):
    result = ()
    for elem1, elem2 in zip(tuple1, tuple2):
        if elem1 == elem2:
            result += (1,)
        else:
            result += (0,)
    return result
