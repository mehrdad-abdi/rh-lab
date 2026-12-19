def and_tuples(tuple1, tuple2):
    result = ()
    for x, y in zip(tuple1, tuple2):
        result += (x & y,), 
    return result
