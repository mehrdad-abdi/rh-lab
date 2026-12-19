def index_multiplication(tuple1, tuple2):
    result = []
    for tuple1_sub, tuple2_sub in zip(tuple1, tuple2):
        multiplied_tuple = tuple(a * b for a, b in zip(tuple1_sub, tuple2_sub))
        result.append(multiplied_tuple)
    return tuple(result)
