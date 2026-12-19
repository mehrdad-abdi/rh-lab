def and_tuples(tuple1, tuple2):
    result = ()
    for item1, item2 in zip(tuple1, tuple2):
        result += ((item1 & item2),)
    return result
