def index_multiplication(tuple1, tuple2):
    result = ()
    for tuple1_sub, tuple2_sub in zip(tuple1, tuple2):
        result_sub = tuple(x * y for x, y in zip(tuple1_sub, tuple2_sub))
        result += (result_sub,)
    return result
